tellraw @a [{"text":"優勝: ","color":"yellow"},{"selector":"@a[tag=iceagone_alive]"}]
title @a subtitle {"selector":"@a[tag=iceagone_alive]"}
title @a title {"text":"優勝","color":"yellow"}
scoreboard players set #state iceagone 0
schedule function iceagone:lobby 3s
