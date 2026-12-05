# 02. 처마형 루버 선반 - 테이퍼 아웃리거 팔 + 기울어진 블레이드
# Rhino 8 ScriptEditor에서 실행 (단위: mm)
# 좌표: 커튼월 앞면 Y=0, 바깥쪽 -Y, 선반 윗면 Z=LEVEL
import math
import rhinoscriptsyntax as rs

WIDTH = 6000.0
ARM_SPACING = 2000.0
DEPTH = 900.0
ARM_T = 20.0
ARM_H_ROOT = 250.0
ARM_H_TIP = 100.0
BLADE_W = 150.0
BLADE_T = 20.0
BLADE_COUNT = 4
BLADE_ANGLE = 35.0
LEVEL = 3000.0


def layer(name, color):
    if not rs.IsLayer(name):
        rs.AddLayer(name, color)
    return name


def extrude_profile(points, direction):
    """닫힌 단면을 direction 벡터만큼 밀어서 닫힌 솔리드를 만든다."""
    crv = rs.AddPolyline(points + [points[0]])
    start = (0, 0, 0)
    path = rs.AddLine(start, direction)
    solid = rs.ExtrudeCurve(crv, path)
    rs.CapPlanarHoles(solid)
    rs.DeleteObjects([crv, path])
    return solid


def main():
    rs.EnableRedraw(False)
    la = layer("LV_Arm", (90, 90, 90))
    lb = layer("LV_Blade", (200, 160, 110))

    # 아웃리거 팔: YZ 평면의 사다리꼴 단면을 X 방향으로 두께만큼 밀기
    n_arms = int(round(WIDTH / ARM_SPACING)) + 1
    for i in range(n_arms):
        x = i * ARM_SPACING - ARM_T / 2.0
        prof = [
            (x, 0, LEVEL),
            (x, -DEPTH, LEVEL),
            (x, -DEPTH, LEVEL - ARM_H_TIP),
            (x, 0, LEVEL - ARM_H_ROOT),
        ]
        arm = extrude_profile(prof, (ARM_T, 0, 0))
        rs.ObjectLayer(arm, la)

    # 블레이드: YZ 평면의 직사각형 단면을 기울인 뒤 X 방향으로 전체 폭만큼 밀기
    step = DEPTH / BLADE_COUNT
    for k in range(BLADE_COUNT):
        cy = -(k + 0.5) * step          # 블레이드 중심 Y
        hw, ht = BLADE_W / 2.0, BLADE_T / 2.0
        a = math.radians(BLADE_ANGLE)
        cz = LEVEL + hw * math.cos(a) + ht * math.sin(a)  # 기울인 뒤 아래 끝이 팔 윗면에 닿도록
        prof = [
            (0, cy - ht, cz - hw),
            (0, cy + ht, cz - hw),
            (0, cy + ht, cz + hw),
            (0, cy - ht, cz + hw),
        ]
        crv = rs.AddPolyline(prof + [prof[0]])
        rs.RotateObject(crv, (0, cy, cz), BLADE_ANGLE, (1, 0, 0))
        path = rs.AddLine((0, 0, 0), (WIDTH, 0, 0))
        blade = rs.ExtrudeCurve(crv, path)
        rs.CapPlanarHoles(blade)
        rs.DeleteObjects([crv, path])
        rs.ObjectLayer(blade, lb)

    rs.EnableRedraw(True)
    rs.ZoomExtents()


main()
