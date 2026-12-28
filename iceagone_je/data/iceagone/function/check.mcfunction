execute store result score #air iceagone run fill ~-15 ~-1 ~-15 ~15 ~25 ~15 minecraft:structure_void replace #minecraft:air
fill ~-15 ~-1 ~-15 ~15 ~25 ~15 minecraft:air replace minecraft:structure_void
execute unless score #air iceagone matches 25947 run return run tellraw @a {"text":"[アイスアゴーン] 上空に空きがありません。開けた場所で実行してください","color":"red"}
execute at @e[type=minecraft:marker,tag=iceagone_origin,limit=1] run forceload remove ~-16 ~-16 ~16 ~16
kill @e[type=minecraft:marker,tag=iceagone_spot]
kill @e[type=minecraft:marker,tag=iceagone_origin]
summon minecraft:marker ~ ~ ~ {Tags:["iceagone_origin"]}
forceload add ~-16 ~-16 ~16 ~16
function iceagone:blocks
