$exclude = @("venv", "rpa_covid19.zip")
$files = Get-ChildItem -Path . -Exclude $exclude
Compress-Archive -Path $files -DestinationPath "rpa_covid19.zip" -Force