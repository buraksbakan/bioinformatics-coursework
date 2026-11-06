package geneProperties;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
/**
 *
 * @author buraksbakan
 */
public class GtfParser {

    private final ArrayList<GtfLine> GtfData = new ArrayList<>(); // Store all parsed files 

    public ArrayList<GtfLine> readingGtf(File gtfFile) throws IOException {

        try (BufferedReader br = new BufferedReader(new FileReader(gtfFile))) {
            String line;

            while ((line = br.readLine()) != null) {

                if (!line.trim().isEmpty() && !line.startsWith("#")) {
                    String[] SplitLine = line.split("\t");

                    GtfLine CurrentLine = GtfLine.GtfLineFromSplitLine(SplitLine);
                    GtfData.add(CurrentLine);
                }
            }
        }
        //Complete parsed lines
        return GtfData;
    }
}