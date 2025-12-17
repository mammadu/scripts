#!/bin/bash

#currently set to run at startup using 'crontab'

#this mounts the Code folder with 'rclone'
# rclone mount gdrive:"Education/Language learning/Pulaar" /mnt/storage/documents/gdrive_pulaar/ --vfs-cache-mode full
# rclone mount gdrive:Code /mnt/storage/code/gdrive_code/ --vfs-cache-mode full

rclone mount 'gdrive:games/totk save' /home/mammadu/.local/share/yuzu/nand/user/save/0000000000000000/0C4E302A321A71109CD5CF2E0BC8E06B/ --vfs-cache-mode full --allow-non-empty &
rclone mount gdrive:"Education/Language learning/Pulaar" /mnt/storage/Documents/gdrive_pulaar/ --vfs-cache-mode full --allow-non-empty &
