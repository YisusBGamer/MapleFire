# 2832935 - reward from resources/item-box-rewards.tsv (chooselevel).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2832935)
item = chr.getConsumeInventory().getItemByItemID(2832935)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2832935)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
