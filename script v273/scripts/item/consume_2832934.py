# 2832934 - reward from resources/item-box-rewards.tsv (chooselevel).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2832934)
item = chr.getConsumeInventory().getItemByItemID(2832934)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2832934)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
