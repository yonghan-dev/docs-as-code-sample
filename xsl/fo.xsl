<?xml version="1.0" encoding="UTF-8"?>
<!-- PDF layout customization on top of the stock DocBook XSL (namespaced) stylesheets.
     The import URI is resolved to the locally installed copy through the XML catalog. -->
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:fo="http://www.w3.org/1999/XSL/Format"
    xmlns:d="http://docbook.org/ns/docbook"
    exclude-result-prefixes="d">

  <xsl:import href="http://docbook.sourceforge.net/release/xsl-ns/current/fo/docbook.xsl"/>

  <!-- Page and fonts -->
  <xsl:param name="paper.type">A4</xsl:param>
  <xsl:param name="body.font.family">sans-serif</xsl:param>
  <xsl:param name="title.font.family">sans-serif</xsl:param>
  <xsl:param name="body.font.master">10</xsl:param>
  <xsl:param name="body.start.indent">0pt</xsl:param>

  <!-- Numbering and navigation -->
  <xsl:param name="section.autolabel">1</xsl:param>
  <xsl:param name="section.label.includes.component.label">1</xsl:param>
  <xsl:param name="fop1.extensions">1</xsl:param>
  <xsl:param name="generate.toc">book toc,title,table</xsl:param>
  <xsl:param name="toc.section.depth">2</xsl:param>

  <!-- Tables: light grid, shaded header -->
  <xsl:param name="table.frame.border.thickness">0.5pt</xsl:param>
  <xsl:param name="table.cell.border.thickness">0.5pt</xsl:param>
  <xsl:param name="table.frame.border.color">#808080</xsl:param>
  <xsl:param name="table.cell.border.color">#808080</xsl:param>
  <xsl:attribute-set name="table.cell.padding">
    <xsl:attribute name="padding">3pt</xsl:attribute>
  </xsl:attribute-set>
  <xsl:template name="table.cell.properties">
    <xsl:param name="bgcolor.pi" select="''"/>
    <xsl:param name="rowsep.inherit" select="1"/>
    <xsl:param name="colsep.inherit" select="1"/>
    <xsl:param name="col" select="1"/>
    <xsl:param name="valign.inherit" select="''"/>
    <xsl:param name="align.inherit" select="''"/>
    <xsl:param name="char.inherit" select="''"/>
    <xsl:if test="ancestor::d:thead">
      <xsl:attribute name="background-color">#1f3a5f</xsl:attribute>
      <xsl:attribute name="color">#ffffff</xsl:attribute>
      <xsl:attribute name="font-weight">bold</xsl:attribute>
    </xsl:if>
    <xsl:attribute name="border">0.5pt solid #808080</xsl:attribute>
  </xsl:template>

  <!-- Section titles in the product colour -->
  <xsl:attribute-set name="section.title.properties">
    <xsl:attribute name="color">#1f3a5f</xsl:attribute>
  </xsl:attribute-set>

  <!-- Monospace for register and field names -->
  <xsl:param name="monospace.font.family">monospace</xsl:param>
</xsl:stylesheet>
