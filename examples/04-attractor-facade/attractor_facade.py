# 04. 어트랙터 파사드 - 점과의 거리에 따라 개구부 크기가 바뀌는 패널
# Rhino 8 ScriptEditor에서 실행 (단위: mm)
import rhinoscriptsyntax as rs

WIDTH = 9000.0
HEIGHT = 6000.0
PANEL = 600.0
ATTRACTOR = (3000.0, 0.0, 2000.0)
MIN_RATIO = 0.10
MAX_RATIO = 0.85


def find_attractor():
    """문서에 'attractor'라는 이름의 점이 있으면 그 위치를 쓴다."""
    ids = rs.ObjectsByName("attractor") or []
    for obj in ids:
        if rs.IsPoint(obj):
            return rs.PointCoordinates(obj)
    return ATTRACTOR


def square_xz(cx, cz, half):
    pts = [
        (cx - half, 0, cz - half), (cx + half, 0, cz - half),
        (cx + half, 0, cz + half), (cx - half, 0, cz + half),
    ]
    return rs.AddPolyline(pts + [pts[0]])


def main():
    if not rs.IsLayer("FC_Panel"):
        rs.AddLayer("FC_Panel", (210, 205, 195))
    a = find_attractor()

    nx = int(WIDTH // PANEL)
    nz = int(HEIGHT // PANEL)
    centers = [((i + 0.5) * PANEL, (j + 0.5) * PANEL)
               for i in range(nx) for j in range(nz)]
    dists = [rs.Distance((cx, 0, cz), a) for cx, cz in centers]
    dmin, dmax = min(dists), max(dists)
    span = (dmax - dmin) or 1.0

    rs.EnableRedraw(False)
    for (cx, cz), d in zip(centers, dists):
        t = (d - dmin) / span                     # 0 = 가장 가까움, 1 = 가장 멂
        ratio = MAX_RATIO - (MAX_RATIO - MIN_RATIO) * t
        outer = square_xz(cx, cz, PANEL / 2.0)
        inner = square_xz(cx, cz, PANEL * ratio / 2.0)
        srf = rs.AddPlanarSrf([outer, inner])
        if srf:
            rs.ObjectLayer(srf, "FC_Panel")
        rs.DeleteObjects([outer, inner])
    rs.EnableRedraw(True)
    rs.ZoomExtents()


main()
