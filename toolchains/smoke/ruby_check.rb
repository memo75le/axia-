code = "MP01"
valid = code.match?(/\AMP\d{2}\z/)
puts "Ruby: #{code} engineering-only=#{valid}"
exit 1 unless valid
