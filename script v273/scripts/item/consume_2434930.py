# 2434930 - reward from resources/item-box-rewards.tsv (random).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2434930)
item = chr.getConsumeInventory().getItemByItemID(2434930)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2434930)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
