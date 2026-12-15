from lunar_converter.engines.documents.spreadsheets import check_package, export_structure

def extract_slides(source, target):
    from pptx import Presentation
    check_package(source)
    deck = Presentation(source)
    if len(deck.slides) > 1000:
        raise ValueError("Presentation exceeds slide limit")
    slides = []
    for index, slide in enumerate(deck.slides, 1):
        shapes = []
        for shape in slide.shapes:
            item = {"id": shape.shape_id, "name": shape.name,
                "left_emu": shape.left, "top_emu": shape.top,
                "width_emu": shape.width, "height_emu": shape.height,
                "rotation": shape.rotation}
            if shape.has_text_frame:
                item["paragraphs"] = [p.text for p in shape.text_frame.paragraphs]
            if shape.has_table:
                item["table"] = [[c.text for c in row.cells] for row in shape.table.rows]
            shapes.append(item)
        slides.append({"number": index, "shapes": shapes})
    return export_structure({"kind": "presentation", "schema_version": 1,
        "width_emu": deck.slide_width, "height_emu": deck.slide_height, "slides": slides}, target)
