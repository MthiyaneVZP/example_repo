# PowerShell Script: ifExample.ps1
# This script demonstrates conditional folder creation using if statements

# Part 1: If statement - Create if_folder if new_folder exists
if (Test-Path "new_folder") {
    New-Item -ItemType Directory -Path "if_folder" -Force
    Write-Host "Created 'if_folder' because 'new_folder' exists."
} else {
    Write-Host "'new_folder' does not exist, so 'if_folder' was not created."
}

# Part 2: If-Else statement - Check if if_folder exists and create appropriate folder
if (Test-Path "if_folder") {
    New-Item -ItemType Directory -Path "hyperionDev" -Force
    Write-Host "'if_folder' exists. Created 'hyperionDev'."
} else {
    New-Item -ItemType Directory -Path "new-projects" -Force
    Write-Host "'if_folder' does not exist. Created 'new-projects'."
}

Write-Host "Script completed successfully!"
