# PowerShell Script: file_cd.ps1
# This script creates folders, navigates into them, creates subfolders, and removes some folders

# Create three new folders at the root level
New-Item -ItemType Directory -Path "Folder1" -Force
New-Item -ItemType Directory -Path "Folder2" -Force
New-Item -ItemType Directory -Path "Folder3" -Force

# Navigate inside Folder1
Set-Location "Folder1"

# Create three new folders inside Folder1
New-Item -ItemType Directory -Path "SubFolder1" -Force
New-Item -ItemType Directory -Path "SubFolder2" -Force
New-Item -ItemType Directory -Path "SubFolder3" -Force

# Go back to the parent directory
Set-Location ".."

# Remove two of the folders created (Folder2 and Folder3)
Remove-Item -Path "Folder2" -Recurse -Force
Remove-Item -Path "Folder3" -Recurse -Force

Write-Host "Script completed successfully!"
