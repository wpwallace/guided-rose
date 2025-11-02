class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == "Aged Brie":
                _update_quality_and_update_sell_in_of_aged_brie(item)
            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                _update_quality_and_update_sell_in_of_backstage_passes(item)
            elif item.name == "Sulfuras, Hand of Ragnaros":
                _update_quality_and_update_sell_in_of_sulfuras(item)
            else:
                _update_quality_and_update_sell_in_of_any_kind_of_item(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)

def _update_quality_and_update_sell_in_of_aged_brie(item):
    if item.sell_in < 1:
        item.quality = min(50, item.quality + 2)
    else:
        item.quality = min(50, item.quality + 1)
    item.sell_in = item.sell_in - 1

def _update_quality_and_update_sell_in_of_backstage_passes(item):
    if 11 <= item.sell_in:
        item.quality = min(50, item.quality + 1)
    elif 6 <= item.sell_in < 11:
        item.quality = min(50, item.quality + 2)
    elif 1 <= item.sell_in < 6:
        item.quality = min(50, item.quality + 3)
    elif item.sell_in < 1:
        item.quality = 0
    item.sell_in = item.sell_in - 1

def _update_quality_and_update_sell_in_of_sulfuras(item):
    if item.name != "Aged Brie" and item.name != "Backstage passes to a TAFKAL80ETC concert":
        if item.quality > 0:
            if item.name != "Sulfuras, Hand of Ragnaros":
                item.quality = item.quality - 1
    else:
        if item.quality < 50:
            item.quality = item.quality + 1
            if item.name == "Backstage passes to a TAFKAL80ETC concert":
                if item.sell_in < 11:
                    if item.quality < 50:
                        item.quality = item.quality + 1
                if item.sell_in < 6:
                    if item.quality < 50:
                        item.quality = item.quality + 1
    if item.name != "Sulfuras, Hand of Ragnaros":
        item.sell_in = item.sell_in - 1
    if item.sell_in < 0:
        if item.name != "Aged Brie":
            if item.name != "Backstage passes to a TAFKAL80ETC concert":
                if item.quality > 0:
                    if item.name != "Sulfuras, Hand of Ragnaros":
                        item.quality = item.quality - 1
            else:
                item.quality = item.quality - item.quality
        else:
            if item.quality < 50:
                item.quality = item.quality + 1

def _update_quality_and_update_sell_in_of_any_kind_of_item(item):
    if item.name != "Aged Brie" and item.name != "Backstage passes to a TAFKAL80ETC concert":
        if item.quality > 0:
            if item.name != "Sulfuras, Hand of Ragnaros":
                item.quality = item.quality - 1
    else:
        if item.quality < 50:
            item.quality = item.quality + 1
            if item.name == "Backstage passes to a TAFKAL80ETC concert":
                if item.sell_in < 11:
                    if item.quality < 50:
                        item.quality = item.quality + 1
                if item.sell_in < 6:
                    if item.quality < 50:
                        item.quality = item.quality + 1
    if item.name != "Sulfuras, Hand of Ragnaros":
        item.sell_in = item.sell_in - 1
    if item.sell_in < 0:
        if item.name != "Aged Brie":
            if item.name != "Backstage passes to a TAFKAL80ETC concert":
                if item.quality > 0:
                    if item.name != "Sulfuras, Hand of Ragnaros":
                        item.quality = item.quality - 1
            else:
                item.quality = item.quality - item.quality
        else:
            if item.quality < 50:
                item.quality = item.quality + 1
