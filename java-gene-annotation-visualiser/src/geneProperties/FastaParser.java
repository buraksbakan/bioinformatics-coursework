package geneProperties;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
/**
 *
 * @author buraksbakan
 */
public class FastaParser { //Reads FASTA and stores it

    private String genomeSequence = ""; //Storage for the genome

    public String parsingFasta(File fastaFile) throws IOException { //Reading FASTA file
        StringBuilder sequence = new StringBuilder();
        /*
        To enhancing the performance of the code my mac couldnt handle the file 
        length even for a single chromosome.
         */

        try (BufferedReader br = new BufferedReader(new FileReader(fastaFile))) { //Reading line by line
            String line;

            while ((line = br.readLine()) != null) {

                if (!line.startsWith(">")) {  //skipping header since there is only one chromosome
                    sequence.append(line.trim()).append("\n");

                }

            }
        }
        genomeSequence = sequence.toString();
        /* Converting and storing from 
        StringBuilder to string*/
        return genomeSequence;
    }

    public String getGenomeSequence() { //Getter method
        return genomeSequence;

    }

}
