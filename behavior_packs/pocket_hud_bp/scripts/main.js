import { world, system } from "@minecraft/server";

const UPDATE_INTERVAL_TICKS = 10;

function formatCoordinate(value) {
  return Math.floor(value).toString();
}

function updateHud() {
  const day = world.getDay() + 1;
  for (const player of world.getAllPlayers()) {
    const { x, y, z } = player.location;
    const line = `§7Days : §f${day}  §8|  §7X: §f${formatCoordinate(x)}  §7Y: §f${formatCoordinate(y)}  §7Z: §f${formatCoordinate(z)}`;
    try {
      player.onScreenDisplay.setActionBar(line);
    } catch (error) {
      // A transient display error for one player should not stop updates for others.
    }
  }
}

system.runInterval(updateHud, UPDATE_INTERVAL_TICKS);
