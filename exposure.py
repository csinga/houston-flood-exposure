"""Flood depth across building footprints."""

from math import isfinite


def overlap(lo, hi, start, size):
    return max(0,min(hi,start+size)-max(lo,start))


def analyze(data):
    size = data["cell_m"]
    if not isfinite(size) or size<=0:
        raise ValueError("Bad cell size")
    reports = {}
    shape = None
    for scenario,grid in data["depth_m"].items():
        dims = (len(grid),len(grid[0]))
        if shape and shape!=dims or any(len(row)!=dims[1] for row in grid):
            raise ValueError("Depth grids must align")
        shape=dims
        results=[]
        for name,(x,y,right,top) in data["buildings"].items():
            if x>=right or y>=top:
                raise ValueError("Footprint has no area")
            area=(right-x)*(top-y)
            known=wet=volume=peak=0
            for i,row in enumerate(grid):
                for j,d in enumerate(row):
                    if d is None:
                        continue
                    if not isfinite(d) or d<0:
                        raise ValueError("Depth must be nonnegative")
                    part=overlap(x,right,j*size,size)*overlap(y,top,i*size,size)
                    known+=part
                    if part and d>0:
                        wet+=part
                        volume+=part*d
                        peak=max(peak,d)
            results.append(dict(building=name,wet_m2=wet,unknown_m2=round(area-known,5),
                                max_m=peak if known else None,
                                mean_known_m=round(volume/known,3) if known else None))
        reports[scenario]=results
    return reports

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
