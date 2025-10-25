import cairo
import math

WIDTH, HEIGHT = 400, 300

surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

ctx.set_source_rgb(1, 1, 1) # bg
ctx.paint()

ctx.set_line_width(2) #tebel garis
ctx.set_source_rgb(0, 0, 0)

# dinding
ctx.rectangle(100, 120, 200, 120)
ctx.stroke_preserve() # garis, tapi gasuah tutup path
ctx.set_source_rgb(0.9, 0.9, 0.9) # warna dinding
ctx.fill()
ctx.set_source_rgb(0, 0, 0) # reset warna garis

# atap
ctx.move_to(90, 120)
ctx.line_to(200, 60) # atas
ctx.line_to(310, 120)
ctx.close_path()
ctx.stroke_preserve()
ctx.set_source_rgb(0.7, 0.7, 0.7) # warna atap
ctx.fill()
ctx.set_source_rgb(0, 0, 0) # reset warna garis

# cerobong
ctx.move_to(110, 108)  # kiri bawah
ctx.line_to(110, 70)   # kiri atas
ctx.line_to(125, 60)   # kanan atas
ctx.line_to(125, 100)   # kanan bawah
ctx.close_path()
ctx.stroke_preserve()
ctx.set_source_rgb(0.8, 0.8, 0.8) # warna cerobong
ctx.fill()
ctx.set_source_rgb(0, 0, 0) # reset

# pintu
ctx.rectangle(180, 180, 40, 60)
ctx.stroke_preserve()
ctx.set_source_rgb(0.6, 0.6, 0.6) # warna pintu
ctx.fill()
ctx.set_source_rgb(0, 0, 0) # reset warna
ctx.arc(210, 210, 2, 0, 2 * math.pi) # gagang pintu :vv
ctx.stroke()


# jendela kiri
ctx.rectangle(115, 140, 50, 40)
ctx.stroke()
ctx.move_to(115, 160) # garis horizontal
ctx.line_to(165, 160)
ctx.stroke()
ctx.move_to(140, 140) # garis vertikal
ctx.line_to(140, 180)
ctx.stroke()

# jendela kanan
ctx.rectangle(235, 140, 50, 40)
ctx.stroke()
ctx.move_to(235, 160) # garis horizontal
ctx.line_to(285, 160)
ctx.stroke()
ctx.move_to(260, 140) # garis vertikal
ctx.line_to(260, 180)
ctx.stroke()

# matahari
ctx.set_source_rgb(1, 0.8, 0) # warna tengahnya
ctx.arc(320, 70, 20, 0, 2 * math.pi)
ctx.fill()
ctx.set_source_rgb(0, 0, 0) # garis matahari
ctx.arc(320, 70, 20, 0, 2 * math.pi) # garis luar matahari
ctx.stroke()

# sinar matahari
for i in range(8):
    angle = i * (2 * math.pi / 8) #  bagi lingkaran menjadi 8 bagian
    ctx.move_to(320 + 20 * math.cos(angle), 70 + 20 * math.sin(angle))
    ctx.line_to(320 + 35 * math.cos(angle), 70 + 35 * math.sin(angle))
    ctx.stroke()

# tanah tp garis aja sih
ctx.move_to(0, 240)
ctx.line_to(WIDTH, 240)
ctx.stroke()


# semak-semak
def draw_bush(x, y):
    ctx.move_to(x, y)
    ctx.curve_to(x - 10, y - 20, x + 10, y - 30, x + 20, y - 20)
    ctx.curve_to(x + 30, y - 40, x + 40, y - 20, x + 50, y)
    ctx.close_path()
    ctx.stroke_preserve()
    ctx.set_source_rgb(0.7, 0.9, 0.7) # warna semak
    ctx.fill()
    ctx.set_source_rgb(0, 0, 0) # reset warna

draw_bush(70, 240) # semak kiri
draw_bush(260, 240) # semak kanan

surface.write_to_png("inimah_rumah.png")
