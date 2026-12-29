# 2635136 - reward from resources/item-box-rewards.tsv (gender).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2635136)
item = chr.getConsumeInventory().getItemByItemID(2635136)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2635136)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
