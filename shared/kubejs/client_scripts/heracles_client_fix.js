// Heracles 2.0.3 on NeoForge never calls HeraclesClient.init(), so a client joining a dedicated server has no
// registry access when the quests arrive and disconnects ("Failed to decode packet ... heracles/sync_quests").
// Single player hides it (the integrated server sets it). Remove this once Heracles fixes it.
try {
  Java.loadClass('earth.terrarium.heracles.client.HeraclesClient').init()
  console.info('[Uptime] Heracles client registry access set')
} catch (e) {
  console.error('[Uptime] Heracles client fix failed: ' + e)
}
