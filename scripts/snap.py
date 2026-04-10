from shapely import LineString, Point

def snap_point(point, survey_segment):
    dist = survey_segment.project(point)
    snapped = survey_segment.interpolate(dist)
    return snapped

def snap_line(line, survey_segment):
    start = Point(line.coords[0])
    end = Point(line.coords[-1])

    snapped_start = snap_point(start, survey_segment)
    snapped_end = snap_point(end, survey_segment)

    return LineString([snapped_start, snapped_end])
