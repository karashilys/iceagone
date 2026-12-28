execute if score #state iceagone matches 1.. run function iceagone:game
execute as @e[type=minecraft:player,tag=iceagone_tp] at @e[type=minecraft:marker,tag=iceagone_origin,limit=1] run function iceagone:watch
