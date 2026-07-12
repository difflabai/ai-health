SKILLS := health-strategy daily-macros

.PHONY: dist check-dist clean

# Package skills/<name>/ -> dist/<name>.skill (a zip with the skill dir at its root)
dist:
	@mkdir -p dist
	@for s in $(SKILLS); do \
		rm -f dist/$$s.skill; \
		(cd skills && zip -qrX ../dist/$$s.skill $$s); \
		echo "built dist/$$s.skill"; \
	done

# Fail if dist/*.skill contents differ from skills/* (used by CI)
check-dist:
	@fail=0; \
	for s in $(SKILLS); do \
		tmp=$$(mktemp -d); \
		if ! unzip -q dist/$$s.skill -d $$tmp 2>/dev/null; then \
			echo "MISSING or unreadable: dist/$$s.skill — run 'make dist'"; fail=1; \
		elif ! diff -r $$tmp/$$s skills/$$s; then \
			echo "STALE: dist/$$s.skill does not match skills/$$s — run 'make dist'"; fail=1; \
		fi; \
		rm -rf $$tmp; \
	done; \
	exit $$fail

clean:
	rm -f dist/*.skill
