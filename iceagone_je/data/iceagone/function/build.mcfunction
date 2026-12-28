execute if score #state iceagone matches 1.. run return run tellraw @a {"text":"[アイスアゴーン] ゲーム中は建設できません。先に /function iceagone:stop","color":"red"}
execute unless dimension minecraft:overworld run return run tellraw @a {"text":"[アイスアゴーン] オーバーワールドで実行してください","color":"red"}
execute align xyz positioned ~0.5 ~15 ~0.5 run function iceagone:check
