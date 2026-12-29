# 2638082 - reward from resources/item-box-rewards.tsv (choose).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2638082)
item = chr.getConsumeInventory().getItemByItemID(2638082)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2638082)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
