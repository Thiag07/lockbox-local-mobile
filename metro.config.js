const { getDefaultConfig } = require("expo/metro-config");
const { withNativeWind } = require("nativewind/metro");

const config = getDefaultConfig(__dirname);
const localWorkers = Number(process.env.LOCKBOX_METRO_WORKERS);
if (Number.isInteger(localWorkers) && localWorkers > 0) {
  config.maxWorkers = localWorkers;
}

module.exports = withNativeWind(config, { input: "./global.css" });
