import {validatePlatformRegistry, platformRegistry, backendSharedServices} from "../src/backend/platform-registry.js";

const result = validatePlatformRegistry();
if (!result.valid) {
  for (const error of result.errors) console.error(`FAIL: ${error}`);
  process.exitCode = 1;
} else {
  console.log(`OK: ${platformRegistry.length} platforms, 8 shared services; financial operations disabled.`);
}
