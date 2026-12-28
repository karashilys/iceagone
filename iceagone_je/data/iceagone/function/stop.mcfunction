schedule clear iceagone:lobby
schedule clear iceagone:count4
schedule clear iceagone:count3
schedule clear iceagone:count2
schedule clear iceagone:count1
schedule clear iceagone:go
scoreboard players set #state iceagone 0
function iceagone:lobby
tellraw @a {"text":"[アイスアゴーン] ゲームを終了しました","color":"aqua"}
