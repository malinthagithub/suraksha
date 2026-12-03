# Manual acceptance tests (not yet executed in a browser)
| Input / action | Expected |
|---|---|
| වහාම OTP අංකය එවන්න | Multiple risk indicators |
| Meeting tomorrow | No obvious signs, not a safety guarantee |
| http://bit.ly/example | URL caution, no network visit |
| Empty input | No scan |
| HTML such as <script>alert(1)</script> | No execution |
| AI consent unchecked | No scan API request |
| AI consent checked without key | Local result plus AI unavailable notice |
| AI consent checked with working key | Advisory text or explicit unavailable notice |
| Edit input while AI pending | Old AI result not displayed |
| Clear | Input and output removed |
| 320px mobile viewport | Controls usable, no horizontal overflow |
| Repeated API requests | Rate limit response |
