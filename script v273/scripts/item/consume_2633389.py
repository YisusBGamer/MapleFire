# 2633389 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2633389)
item = chr.getConsumeInventory().getItemByItemID(2633389)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2633389)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
