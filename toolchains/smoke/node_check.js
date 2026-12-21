const code = "MP01";
const valid = /^MP\d{2}$/.test(code);
console.log(`Node.js: ${code} engineering-only=${valid}`);
if (!valid) process.exit(1);
