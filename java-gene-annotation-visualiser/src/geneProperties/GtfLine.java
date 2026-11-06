/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package geneProperties;

/**
 *
 * @author buraksbakan
 */
public class GtfLine { // One line of Gtf file parsed and Storage spaces for each columns

    private String Chromosome = null;
    private String Source = null;
    private String Feature = null;
    private Integer Start = null;
    private Integer End = null;
    private String Score = null;
    private String Strand = null;
    private String Frame = null;
    private String Attribute = null;

    @SuppressWarnings("UnnecessaryTemporaryOnConversionFromString")
    private GtfLine(String chromosome, String source, String feature,
            String start, String end, String score, String strand,
            String frame, String attribute) {
        Chromosome = chromosome;
        Source = source;
        Feature = feature;
        Start = Integer.parseInt(start); // Taking gene locations as integers
        End = Integer.parseInt(end);
        Score = score;
        Strand = strand;
        Frame = frame;
        Attribute = attribute;
    }

    public static GtfLine GtfLineFromSplitLine(String[] SplitLine) {
        return new GtfLine(
                SplitLine[0], //Assigning locations to each data type starting from Chromosome to Attribute
                SplitLine[1],
                SplitLine[2],
                SplitLine[3],
                SplitLine[4],
                SplitLine[5],
                SplitLine[6],
                SplitLine[7],
                SplitLine[8]
        );
    }

    public Object[] TableObjectFromGtfLine() { //Returning objects to be displayed based on the location 
        return new Object[]{this.Chromosome, this.Source, this.Feature, 
            this.Start, this.End, this.Score, this.Strand, this.Frame, 
            this.Attribute};
    }

}
