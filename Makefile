# Parameters
m ?= Default message from Makefile commit
file ?= .\refraction_anim.py
scene ?= Refraction

interactive_render:
	@manim $(file) $(scene) --renderer=opengl -p --fullscreen

test_render:
	@echo "Rendering..."
	@manim $(file) $(scene)

final_render:
	@echo "Final render..."
	@manim $(file) $(scene) -qh

commit:
	@echo "Commiting changes..."
	@git add .
	@git commit -m "$(m)"

push:
	@echo "Pushing to main branch..."
	@git push origin main

pull:
	@echo "Pulling from main branch..."
	@git pull origin main


.PHONY: interactive_render test_render final_render commit push pull