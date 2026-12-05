# 01. 커튼월 - 멀리언/트랜섬 그리드 + 유리 패널
# Rhino 8 ScriptEditor에서 실행 (단위: mm)
import rhinoscriptsyntax as rs

WIDTH = 6000.0
HEIGHT = 3600.0
BAY = 1500.0
TRANSOMS = [900.0, 2700.0]
PROFILE_W = 50.0   # 부재 폭 (입면에서 보이는 두께)
PROFILE_D = 150.0  # 부재 깊이 (Y 방향)
GLASS_T = 24.0


def box(x0, y0, z0, x1, y1, z1):
    """두 모서리 좌표로 직육면체를 만든다."""
    pts = [
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
    ]
    return rs.AddBox(pts)


def layer(name, color):
    if not rs.IsLayer(name):
        rs.AddLayer(name, color)
    return name


def main():
    rs.EnableRedraw(False)
    lm = layer("CW_Mullion", (80, 80, 80))
    lt = layer("CW_Transom", (120, 120, 120))
    lg = layer("CW_Glass", (150, 200, 230))
    hw = PROFILE_W / 2.0

    # 세로 멀리언 위치
    n_bays = max(1, int(round(WIDTH / BAY)))
    xs = [WIDTH * i / n_bays for i in range(n_bays + 1)]
    for x in xs:
        obj = box(x - hw, 0, 0, x + hw, PROFILE_D, HEIGHT)
        rs.ObjectLayer(obj, lm)

    # 가로 트랜섬 (바닥, 중간, 꼭대기)
    zs = [hw] + list(TRANSOMS) + [HEIGHT - hw]
    for i in range(n_bays):
        for z in zs:
            obj = box(xs[i] + hw, 0, z - hw, xs[i + 1] - hw, PROFILE_D, z + hw)
            rs.ObjectLayer(obj, lt)

    # 유리 패널 (멀리언 깊이 가운데)
    y0 = PROFILE_D / 2.0 - GLASS_T / 2.0
    for i in range(n_bays):
        for j in range(len(zs) - 1):
            obj = box(xs[i] + hw, y0, zs[j] + hw,
                      xs[i + 1] - hw, y0 + GLASS_T, zs[j + 1] - hw)
            rs.ObjectLayer(obj, lg)

    rs.EnableRedraw(True)
    rs.ZoomExtents()


main()
