execute store result score #n iceagone if entity @a[tag=iceagone_alive]
execute if score #n iceagone matches 0 run return run function iceagone:draw
execute if score #start iceagone matches 2.. if score #n iceagone matches 1 run function iceagone:win
