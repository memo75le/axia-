import {platformSpecifications, validatePlatformSpecifications} from "../src/backend/platform-specifications.js";

const result = validatePlatformSpecifications();
if (!result.valid) {
  for (const error of result.errors) console.error(`FAIL: ${error}`);
  process.exitCode = 1;
} else {
  console.log(`OK: ${platformSpecifications.length} platform specifications.`);
}
