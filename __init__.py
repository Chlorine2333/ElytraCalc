# -*- coding: utf-8 -*-
from mcdreforged.api.decorator import new_thread
from mcdreforged.command.command_source import PlayerCommandSource
from mcdreforged.plugin.si.plugin_server_interface import PluginServerInterface
from mcdreforged.api.command import SimpleCommandBuilder, Integer
from mcdreforged.api.types import *
import minecraft_data_api as api
import math as m

HELP_MESSAGE = """§7!!ec 2p <x1> <y1> <z1> <x2> <y2> <z2>§r  §6计算两点之间鞘翅平飞滑翔时需要向上飞行的距离§r
§7!!ec ep <x> <y> <z>§r  §6计算玩家当前所在坐标点到目标点鞘翅平飞滑翔时需要向上飞行的距离§r
§7!!ec§r  §6显示该列表§r
"""

def calc_up(sx: int, sy: int, sz: int, ox: int, oy: int, oz: int) -> float:
    """
    calculate how many blocks you need to fly up.
    :param sx: x-coordinate of the starting point,int
    :param sy: y-coordinate of the starting point,int
    :param sz: z-coordinate of the starting point,int
    :param ox: x-coordinate of the final point,int
    :param oy: y-coordinate of the final point,int
    :param oz: z-coordinate of the final point,int
    :return: fly up number,float
    """
    start_point = (sx, sy, sz)
    end_point = (ox, oy, oz)

    dx = end_point[0] - start_point[0]
    dz = end_point[2] - start_point[2]

    horizontal_distance = m.sqrt(dx ** 2 + dz ** 2)

    fall_height = horizontal_distance / 10.1
    start_y = end_point[1] + fall_height

    return start_y


@new_thread("point_calc")
def end_point_calc(src:PlayerCommandSource, resr):
    if src.is_player:
        player = src.player
        pos_start = api.get_player_info(player, "Pos")
        pos_end = (resr["x"], resr["y"], resr["z"])
        res_y = calc_up(pos_start[0], pos_start[1], pos_start[2], pos_end[0], pos_end[1], pos_end[2])
        src.reply(f"§6你需要向上飞行至§r§ay={str(res_y)}§r§6处后向目标方向平飞§r")
    else:
        src.reply("§4禁止腐竹用后台娱乐§r")

@new_thread("points_calc")
def points_calc(src:PlayerCommandSource, resr):
    if src.is_player:
        res_y = calc_up(resr["x1"], resr["y1"], resr["z1"], resr["x2"], resr["y2"], resr["z2"])
        src.reply(f"§6从出发点向上飞行至§r§ay={str(res_y)}§r§6处后向目标方向平飞可以到达目标点§r")
    else:
        src.reply("§4禁止腐竹用后台娱乐§r")

def help_message(src: PlayerCommandSource):
    src.reply(HELP_MESSAGE)

def on_load(server:PluginServerInterface, old):
    server.register_help_message("!!ec", "Elytra Calc 插件帮助")

    builder = SimpleCommandBuilder()

    builder.arg("x", Integer)
    builder.arg("y", Integer)
    builder.arg("z", Integer)
    builder.arg("x1", Integer)
    builder.arg("y1", Integer)
    builder.arg("z1", Integer)
    builder.arg("x2", Integer)
    builder.arg("y2", Integer)
    builder.arg("z2", Integer)

    builder.command("!!ec", help_message)
    builder.command("!!ec ep <x> <y> <z>", end_point_calc)
    builder.command("!!ec 2p <x1> <y1> <z1> <x2> <y2> <z2>", points_calc)



    builder.register(server)
