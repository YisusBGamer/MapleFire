# 2636078 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2636078)
item = chr.getConsumeInventory().getItemByItemID(2636078)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2636078)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
