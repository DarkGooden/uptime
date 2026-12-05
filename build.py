"""Builds the Uptime modpacks as Modrinth packs (.mrpack).

For each pack in packs/<id>/pack.json: picks the newest NeoForge 1.21.1 version of every listed Modrinth project,
adds their required dependencies, writes modrinth.index.json and zips it with the pack's overrides (config, kubejs,
quests...) plus the shared overrides into dist/<Name>-<version>.mrpack.

Advanced Datacenter is not on Modrinth yet, so its jar (from ../datacenter/build/libs) goes in overrides/mods.

Usage:
  python build.py                      # build every pack
  python build.py uptime               # build one pack
  python build.py uptime --download D  # also download the server-side jars into D/mods (for a boot test)
"""
import hashlib, json, os, shutil, sys, zipfile
import requests

API = "https://api.modrinth.com/v2"
HEADERS = {"User-Agent": "uptime-modpack-builder/1.0"}
MC, LOADER = "1.21.1", "neoforge"
HERE = os.path.dirname(os.path.abspath(__file__))
DATACENTER_LIBS = os.path.join(HERE, "..", "datacenter", "build", "libs")


def get(path, **params):
    r = requests.get(API + path, headers=HEADERS, params=params, timeout=30)
    r.raise_for_status()
    return r.json()


def newest(project):
    versions = get(f"/project/{project}/version", loaders=json.dumps([LOADER]), game_versions=json.dumps([MC]))
    if not versions:
        raise SystemExit(f"{project}: no {LOADER} {MC} version on Modrinth")
    release = [v for v in versions if v["version_type"] == "release"]
    return (release or versions)[0]


def side(value):
    return {"required": "required", "optional": "optional", "unsupported": "unsupported"}.get(value, "optional")


def resolve(slugs):
    """Every listed project and its required dependencies: {project id: (project, version)}."""
    todo, done = list(slugs), {}
    while todo:
        ref = todo.pop(0)
        project = get(f"/project/{ref}")
        if project["id"] in done:
            continue
        version = newest(project["id"])
        done[project["id"]] = (project, version)
        for d in version["dependencies"]:
            if d["dependency_type"] == "required" and d.get("project_id") and d["project_id"] not in done:
                todo.append(d["project_id"])
    return done


def datacenter_jar():
    jars = sorted(f for f in os.listdir(DATACENTER_LIBS) if f.startswith("advanced-datacenter-") and f.endswith(".jar")
                  and "sources" not in f)
    if not jars:
        raise SystemExit("build Advanced Datacenter first (../datacenter: ./gradlew build)")
    jars.sort(key=lambda f: [int(x) if x.isdigit() else x for x in f[len("advanced-datacenter-"):-4].split(".")])
    return os.path.join(DATACENTER_LIBS, jars[-1])


def build(pack_id, download=None):
    pack_dir = os.path.join(HERE, "packs", pack_id)
    meta = json.load(open(os.path.join(pack_dir, "pack.json"), encoding="utf-8"))
    resolved = resolve(meta["mods"])
    files, lines = [], []
    for project, version in sorted(resolved.values(), key=lambda pv: pv[0]["title"].lower()):
        f = next((x for x in version["files"] if x["primary"]), version["files"][0])
        env = {"client": side(project["client_side"]), "server": side(project["server_side"])}
        if project["slug"] in meta.get("client_optional", []):
            env["client"] = "optional"
        files.append({"path": f"mods/{f['filename']}", "hashes": {"sha1": f["hashes"]["sha1"], "sha512": f["hashes"]["sha512"]},
                      "env": env, "downloads": [f["url"]], "fileSize": f["size"]})
        lines.append(f"| {project['title']} | {version['version_number']} | {env['client']} / {env['server']} |")
        if download and env["server"] != "unsupported":
            os.makedirs(os.path.join(download, "mods"), exist_ok=True)
            target = os.path.join(download, "mods", f["filename"])
            if not os.path.exists(target):
                data = requests.get(f["url"], headers=HEADERS, timeout=120).content
                if hashlib.sha1(data).hexdigest() != f["hashes"]["sha1"]:
                    raise SystemExit(f"bad hash: {f['filename']}")
                open(target, "wb").write(data)
    index = {"formatVersion": 1, "game": "minecraft", "versionId": meta["version"], "name": meta["name"],
             "summary": meta["summary"], "files": files,
             "dependencies": {"minecraft": MC, "neoforge": meta["neoforge"]}}
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    out = os.path.join(HERE, "dist", f"{meta['name'].replace(' ', '-')}-{meta['version']}.mrpack")
    jar = datacenter_jar()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(index, indent=1))
        for base in (os.path.join(HERE, "shared"), os.path.join(pack_dir, "overrides")):
            for root, _, names in os.walk(base):
                for n in names:
                    full = os.path.join(root, n)
                    z.write(full, "overrides/" + os.path.relpath(full, base).replace(os.sep, "/"))
        z.write(jar, "overrides/mods/" + os.path.basename(jar))
    if download:
        shutil.copy(jar, os.path.join(download, "mods"))
        for base in (os.path.join(HERE, "shared"), os.path.join(pack_dir, "overrides")):
            if os.path.isdir(base):
                shutil.copytree(base, download, dirs_exist_ok=True)
    with open(os.path.join(pack_dir, "MODS.md"), "w", encoding="utf-8", newline="\n") as m:
        m.write(f"# {meta['name']} {meta['version']}: mods\n\nGenerated by build.py. Advanced Datacenter "
                f"({os.path.basename(jar)}) goes in the pack's overrides.\n\n| Mod | Version | Client / server |\n|---|---|---|\n")
        m.write("\n".join(lines) + "\n")
    print(f"{out}: {len(files)} mods from Modrinth + Advanced Datacenter")


if __name__ == "__main__":
    args = sys.argv[1:]
    dl = None
    if "--download" in args:
        i = args.index("--download")
        dl = args[i + 1]
        del args[i:i + 2]
    for pid in args or sorted(os.listdir(os.path.join(HERE, "packs"))):
        build(pid, dl)
