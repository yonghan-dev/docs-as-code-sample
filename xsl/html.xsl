<?xml version="1.0" encoding="UTF-8"?>
<!-- HTML output customization on top of the stock DocBook XSL (namespaced) stylesheets. -->
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

  <xsl:import href="http://docbook.sourceforge.net/release/xsl-ns/current/html/docbook.xsl"/>

  <xsl:param name="html.stylesheet">style.css</xsl:param>
  <xsl:param name="section.autolabel">1</xsl:param>
  <xsl:param name="section.label.includes.component.label">1</xsl:param>
  <xsl:param name="generate.toc">book toc,title,table</xsl:param>
  <xsl:param name="toc.section.depth">2</xsl:param>
  <xsl:param name="table.borders.with.css">1</xsl:param>
</xsl:stylesheet>
