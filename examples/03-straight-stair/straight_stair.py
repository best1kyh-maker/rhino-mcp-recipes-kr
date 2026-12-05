# 03. 직선 계단 - 층고에 맞춰 단 수 자동 계산
# Rhino 8 ScriptEditor에서 실행 (단위: mm)
import math
import rhinoscriptsyntax as rs

FLOOR_HEIGHT = 3000.0
MAX_RISER = 180.0
TREAD = 280.0
WIDTH = 1200.0


def box(x0, y0, z0, x1, y1, z1):
    pts = [
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
    ]
    return rs.AddBox(pts)


def main():
    if not rs.IsLayer("ST_Step"):
        rs.AddLayer("ST_Step", (160, 140, 120))

    risers = int(math.ceil(FLOOR_HEIGHT / MAX_RISER))
    riser = FLOOR_HEIGHT / risers
    treads = risers - 1  # 마지막 단은 위층 바닥

    rs.EnableRedraw(False)
    for i in range(treads):
        step = box(0, i * TREAD, 0, WIDTH, (i + 1) * TREAD, (i + 1) * riser)
        rs.ObjectLayer(step, "ST_Step")
    rs.EnableRedraw(True)
    rs.ZoomExtents()

    print("단 수(챌판): {}  단 높이: {:.1f}  디딤판: {}개  수평 길이: {:.0f}".format(
        risers, riser, treads, treads * TREAD))


main()
