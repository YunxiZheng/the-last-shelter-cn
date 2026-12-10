window.CODEX_DATA = {
 "turrets": [
  {
   "id": "fast",
   "name": "速射机枪",
   "en": "RAPID-FIRE MINIGUN",
   "tag": "轻型 · 对群",
   "desc": "双管速射武器，装填间隔极短。面对成群轻型虫子时，它是性价比最高的火力。",
   "unlock": "第 1 关解锁",
   "image": "assets/units/fast1.png",
   "levels": [
    {
     "lv": 1,
     "hp": 300,
     "dmg": 30,
     "interval": 0.2,
     "range": 180,
     "cost": 100,
     "upgrade": 120,
     "image": "assets/units/fast1.png"
    },
    {
     "lv": 2,
     "hp": 300,
     "dmg": 45,
     "interval": 0.2,
     "range": 180,
     "cost": 120,
     "upgrade": 140,
     "image": "assets/units/fast2.png"
    },
    {
     "lv": 3,
     "hp": 300,
     "dmg": 60,
     "interval": 0.2,
     "range": 180,
     "cost": 140,
     "upgrade": null,
     "image": "assets/units/fast3.png"
    }
   ]
  },
  {
   "id": "heavy",
   "name": "重型火炮",
   "en": "HEAVY WEAPON",
   "tag": "重型 · 单点",
   "desc": "单发高伤害，装填较慢。用来点杀高血量目标，配合机枪清理杂兵效果最好。",
   "unlock": "第 2 关解锁 · 2 级升级第 4 关 · 3 级升级第 8 关",
   "image": "assets/units/heavy1.png",
   "levels": [
    {
     "lv": 1,
     "hp": 350,
     "dmg": 800,
     "interval": 2.3,
     "range": 170,
     "cost": 150,
     "upgrade": 180,
     "image": "assets/units/heavy1.png"
    },
    {
     "lv": 2,
     "hp": 350,
     "dmg": 1200,
     "interval": 2.2,
     "range": 170,
     "cost": 180,
     "upgrade": 200,
     "image": "assets/units/heavy2.png"
    },
    {
     "lv": 3,
     "hp": 350,
     "dmg": 1600,
     "interval": 2.1,
     "range": 170,
     "cost": 200,
     "upgrade": null,
     "image": "assets/units/heavy3.png"
    }
   ]
  },
  {
   "id": "rocket",
   "name": "火箭炮",
   "en": "ROCKET LAUNCHER",
   "tag": "范围 · 重击",
   "desc": "发射火箭，爆炸造成范围伤害，射程最远。装填极慢，但一发就能清掉一片敌人。",
   "unlock": "第 5 关解锁 · 2 级升级第 11 关 · 3 级升级第 14 关",
   "image": "assets/units/rocket1.png",
   "levels": [
    {
     "lv": 1,
     "hp": 200,
     "dmg": 2000,
     "interval": 3.4,
     "range": 200,
     "cost": 250,
     "upgrade": 250,
     "image": "assets/units/rocket1.png"
    },
    {
     "lv": 2,
     "hp": 200,
     "dmg": 3000,
     "interval": 3.2,
     "range": 200,
     "cost": 250,
     "upgrade": 270,
     "image": "assets/units/rocket2.png"
    },
    {
     "lv": 3,
     "hp": 200,
     "dmg": 4000,
     "interval": 3.0,
     "range": 200,
     "cost": 270,
     "upgrade": null,
     "image": "assets/units/rocket3.png"
    }
   ]
  },
  {
   "id": "miner",
   "name": "能量采集器",
   "en": "ENERGY UNIT",
   "tag": "经济 · 不攻击",
   "desc": "从能量裂隙中提取资源，每 5 秒为基地提供一次资源。越早建造，收益越高。",
   "unlock": "第 3 关解锁 · 2 级升级第 9 关 · 3 级升级第 12 关",
   "image": "assets/units/miner1.png",
   "support": true,
   "levels": [
    {
     "lv": 1,
     "hp": 300,
     "income": 2,
     "range": 0,
     "cost": 200,
     "upgrade": 100,
     "image": "assets/units/miner1.png"
    },
    {
     "lv": 2,
     "hp": 300,
     "income": 3,
     "range": 0,
     "cost": 100,
     "upgrade": 150,
     "image": "assets/units/miner2.png"
    },
    {
     "lv": 3,
     "hp": 300,
     "income": 4,
     "range": 0,
     "cost": 150,
     "upgrade": null,
     "image": "assets/units/miner3.png"
    }
   ]
  }
 ],
 "enemies": [
  {
   "id": "e1",
   "name": "绿眼幼蠕",
   "en": "LARVA",
   "image": "assets/units/e1.png",
   "hp": 187,
   "speed": 40,
   "dmg": 7,
   "interval": 1.0,
   "threat": 1,
   "desc": "最常见的入侵者。单体威胁很低，但总是成群出现，别让它们磨掉炮台的血。"
  },
  {
   "id": "e2",
   "name": "黑棘蛛",
   "en": "SPINNER",
   "image": "assets/units/e2.png",
   "hp": 225,
   "speed": 40,
   "dmg": 10,
   "interval": 1.0,
   "threat": 1,
   "desc": "移动迅速的小型蜘蛛，会贴着防线边缘快速穿插。"
  },
  {
   "id": "e3",
   "name": "角甲虫",
   "en": "HORN BEETLE",
   "image": "assets/units/e3.png",
   "hp": 395,
   "speed": 37,
   "dmg": 15,
   "interval": 1.0,
   "threat": 2,
   "desc": "披着硬甲的甲虫，血量与攻击都高于幼虫，是中期波次的主力。"
  },
  {
   "id": "e4",
   "name": "紫血螨",
   "en": "BLOOD MITE",
   "image": "assets/units/e4.png",
   "hp": 853,
   "speed": 33,
   "dmg": 7,
   "interval": 1.0,
   "threat": 2,
   "desc": "臃肿的寄生螨。移动缓慢、攻击偏弱，但血量很厚，适合用火箭炮处理。"
  },
  {
   "id": "e5",
   "name": "褐尾蝎",
   "en": "STINGER",
   "image": "assets/units/e5.png",
   "hp": 2091,
   "speed": 31,
   "dmg": 35,
   "interval": 1.0,
   "threat": 3,
   "desc": "尾刺威力可观，能较快拆掉无人维修的炮台。优先集火。"
  },
  {
   "id": "e6",
   "name": "赤翼刺虫",
   "en": "RIPPER",
   "image": "assets/units/e6.png",
   "hp": 5434,
   "speed": 30,
   "dmg": 5,
   "interval": 0.1,
   "threat": 3,
   "desc": "攻击间隔只有 0.1 秒，单次伤害低却会持续啃咬。让它贴近防线非常危险。"
  },
  {
   "id": "e7",
   "name": "金钳虫",
   "en": "GOLDEN CLAW",
   "image": "assets/units/e7.png",
   "hp": 14460,
   "speed": 23,
   "dmg": 79,
   "interval": 1.0,
   "threat": 4,
   "desc": "巨钳一击就能重创炮台，血量极高、推进缓慢。需要重火力提前拦截。"
  },
  {
   "id": "e8",
   "name": "铁甲巨蠕",
   "en": "IRON WORM",
   "image": "assets/units/e8.png",
   "hp": 38828,
   "speed": 20,
   "dmg": 40,
   "interval": 1.0,
   "threat": 5,
   "desc": "最终的巨型蠕虫，血量惊人但移动最慢。把最强的火力留给它。"
  }
 ]
};
