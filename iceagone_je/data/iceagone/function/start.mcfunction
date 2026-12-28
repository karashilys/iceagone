execute unless entity @e[type=minecraft:marker,tag=iceagone_origin,limit=1] run return run tellraw @a {"text":"[アイスアゴーン] 先に /function iceagone:build を実行してください","color":"red"}
schedule clear iceagone:lobby
title @a reset
schedule clear iceagone:count4
schedule clear iceagone:count3
schedule clear iceagone:count2
schedule clear iceagone:count1
schedule clear iceagone:go
tag @a remove iceagone_alive
tag @a remove iceagone_tp
tag @a remove iceagone_placed
gamerule minecraft:fall_damage false
gamerule minecraft:pvp false
gamerule minecraft:mob_griefing true
gamerule minecraft:keep_inventory true
gamerule minecraft:immediate_respawn true
execute at @e[type=minecraft:marker,tag=iceagone_origin,limit=1] run function iceagone:ice
gamemode adventure @a
execute at @e[type=minecraft:marker,tag=iceagone_origin,limit=1] run tp @a ~ ~23 ~
tag @a add iceagone_alive
scoreboard players set @a iceagone_deaths 0
scoreboard players set @a iceagone_left 0
execute store result score #start iceagone if entity @a
scoreboard players set #state iceagone 1
title @a title "5"
schedule function iceagone:count4 1s
schedule function iceagone:count3 2s
schedule function iceagone:count2 3s
schedule function iceagone:count1 4s
schedule function iceagone:go 5s
