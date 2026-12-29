# 2635405 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2635405)
item = chr.getConsumeInventory().getItemByItemID(2635405)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2635405)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
