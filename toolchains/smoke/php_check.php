<?php
$code = "MP01";
$valid = preg_match("/^MP[0-9]{2}$/", $code) === 1;
echo "PHP: {$code} engineering-only=" . ($valid ? "true" : "false") . PHP_EOL;
exit($valid ? 0 : 1);
