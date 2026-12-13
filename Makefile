# AsciiDoc -> DocBook 5 -> (XSLT) -> XSL-FO -> PDF, and DocBook -> HTML.
DOC      ?= datasheet
SRC      := docs/$(DOC)/main.adoc
OUT      := build/$(DOC)
DBK      := $(OUT)/$(DOC).xml
PDF      := $(OUT)/$(DOC).pdf
HTML     := $(OUT)/html/index.html

.PHONY: all check generate pdf html diff clean

all: check pdf html

generate:
	python3 tools/gen_registers.py data/registers.yaml docs/$(DOC)/generated/registers.adoc

check: generate
	python3 tools/check_terms.py docs
	python3 tools/check_xrefs.py docs

$(DBK): generate
	@mkdir -p $(OUT)
	asciidoctor -b docbook5 --failure-level=WARN -o $@ $(SRC)
	xmllint --noout $@

pdf: $(DBK)
	xsltproc -o $(OUT)/$(DOC).fo xsl/fo.xsl $(DBK)
	fop -q -fo $(OUT)/$(DOC).fo -pdf $(PDF)
	@echo "PDF  -> $(PDF)"

html: $(DBK)
	@mkdir -p $(OUT)/html
	xsltproc -o $(HTML) xsl/html.xsl $(DBK)
	cp xsl/style.css $(OUT)/html/
	@echo "HTML -> $(HTML)"

# Compare the current PDF with a previous release: make diff OLD=path/to/old.pdf
diff: pdf
	python3 tools/pdfdiff.py $(OLD) $(PDF) -o $(OUT)/diff-report.html

clean:
	rm -rf build docs/*/generated
