"""Read-only seconds-based assembly audit; not a media decoder or renderer."""
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def seconds(value, field):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Decimal)):
        raise ValueError(field + ": expected numeric seconds")
    try:
        n = Decimal(str(value))
    except InvalidOperation:
        raise ValueError(field + ": invalid number")
    if not n.is_finite() or n < 0 or n > Decimal("10000000"):
        raise ValueError(field + ": out of range")
    if n.as_tuple().exponent < -6:
        raise ValueError(field + ": use at most six decimal places")
    return n


def audit(doc):
    if not isinstance(doc, dict):
        raise ValueError("root must be an object")
    if set(doc) - {"mode", "sources", "clips"}:
        raise ValueError("unsupported root fields")
    if doc.get("mode") != "gapless_speed1":
        raise ValueError("only gapless_speed1 is supported; no transitions or speed ramps")
    sources, clips = doc.get("sources"), doc.get("clips")
    if not isinstance(sources, list) or not sources or not isinstance(clips, list) or not clips:
        raise ValueError("nonempty sources and clips required")
    if len(sources) > 10000 or len(clips) > 10000:
        raise ValueError("at most 10000 sources and 10000 clips")
    durations = {}
    for src in sources:
        if not isinstance(src, dict):
            raise ValueError("source must be an object")
        if set(src) - {"id", "duration"}:
            raise ValueError("unsupported source fields")
        sid = src.get("id")
        if not isinstance(sid, str) or not sid.strip() or sid in durations:
            raise ValueError("missing or duplicate source id")
        duration = seconds(src.get("duration"), "source.duration")
        if duration <= 0:
            raise ValueError("source duration must be positive")
        durations[sid] = duration
    cursor = Decimal(0)
    seen, result = set(), []
    for clip in clips:
        if not isinstance(clip, dict):
            raise ValueError("clip must be an object")
        if set(clip) - {"id", "source", "in", "out", "start", "speed"}:
            raise ValueError("unsupported clip fields")
        cid, sid = clip.get("id"), clip.get("source")
        if not isinstance(cid, str) or not cid.strip() or cid in seen:
            raise ValueError("missing or duplicate clip id")
        seen.add(cid)
        if not isinstance(sid, str) or sid not in durations:
            raise ValueError("unknown source")
        if "speed" in clip and seconds(clip["speed"], "speed") != 1:
            raise ValueError("only speed 1 is supported")
        a = seconds(clip.get("in"), cid + ".in")
        b = seconds(clip.get("out"), cid + ".out")
        start = seconds(clip.get("start"), cid + ".start")
        if b <= a or b > durations[sid]:
            raise ValueError(cid + ": invalid or out-of-bounds source range")
        if start != cursor:
            raise ValueError(cid + ": gap or overlap in ordered clips")
        duration = b - a
        end = start + duration
        result.append({"id": cid, "source": sid, "duration": format(duration, "f"),
                       "start": format(start, "f"), "end": format(end, "f")})
        cursor = end
    return {"status": "timing_consistent_under_declared_metadata",
            "duration_seconds": format(cursor, "f"), "clips": result,
            "limits": "No frame-rate, media-file existence, decode, audio-sync or visual continuity checks."}


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: python3 -B timeline_audit.py INPUT.json")
        doc = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"),
                         parse_float=Decimal, parse_constant=lambda s: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
        result = audit(doc)
        code = 0
    except (OSError, ValueError) as exc:
        result, code = {"status": "invalid", "error": str(exc)}, 2
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
