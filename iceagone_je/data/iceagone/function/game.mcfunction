execute as @a[tag=iceagone_alive,scores={iceagone_deaths=1..}] run function iceagone:out
execute as @a[tag=iceagone_alive,scores={iceagone_left=1..}] run function iceagone:out
execute if score #state iceagone matches 2 at @e[type=minecraft:marker,tag=iceagone_origin,limit=1] positioned ~-15 ~ ~-15 run kill @a[tag=iceagone_alive,dx=29,dy=2,dz=29]
execute if score #state iceagone matches 2 run function iceagone:judge
