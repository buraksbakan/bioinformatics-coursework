kmer_genome_estimate <- function(histo_file, skip = 3) {
  df <- read.table(histo_file)
  
  # safety: require 2 columns
  if (ncol(df) < 2) stop("File does not look like a jellyfish histo: ", histo_file)
  
  start_row <- skip + 1
  if (nrow(df) < start_row) stop("Not enough rows after skipping error kmers: ", histo_file)
  
  # total kmers (coverage * frequency), excluding low-coverage error region
  totKmers <- sum(as.numeric(df[start_row:nrow(df), 1]) * df[start_row:nrow(df), 2])
  
  # peak coverage (modal depth) excluding error region
  peak_row <- which.max(df[start_row:nrow(df), 2]) + (start_row - 1)
  peak_cov <- df[peak_row, 1]
  
  genome_size <- totKmers / peak_cov
  
  data.frame(
    file = histo_file,
    totKmers = totKmers,
    peak_cov = peak_cov,
    genome_size_bp = genome_size
  )
}

files <- c(
  "corrected_total_13mer_out.histo",
  "corrected_total_17mer.histo",
  "corrected_total_23mer_out.histo",
  "uncorrected_total_13mer_out.histo",
  "uncorrected_total_17mer_out.histo",
  "uncorrected_total_23mer_out.histo"
)

results <- do.call(rbind, lapply(files, kmer_genome_estimate))
results

plot_kmer <- function(histo_file, title_text) {
  df <- read.table(histo_file)
  
  plot(
    df[1:200, 1],
    df[1:200, 2],
    type = "l",
    xlab = "k-mer coverage",
    ylab = "Frequency",
    main = title_text
  )
}
plot_kmer_log <- function(histo_file, title_text) {
  df <- read.table(histo_file)
  
  plot(
    df[1:200, 1],
    log10(df[1:200, 2] + 1),
    type = "l",
    xlab = "k-mer coverage",
    ylab = "log10(Frequency)",
    main = title_text
  )
}
plot_kmer_log <- function(histo_file, title_text) {
  df <- read.table(histo_file)
  
  plot(
    df[1:200, 1],
    log10(df[1:200, 2] + 1),
    type = "l",
    xlab = "k-mer coverage",
    ylab = "log10(Frequency)",
    main = title_text
  )
}

par(mfrow = c(1, 2))

plot_kmer_log("uncorrected_total_23mer_out.histo", "Uncorrected 23-mer (log scale)")
plot_kmer_log("corrected_total_23mer_out.histo", "Corrected 23-mer (log scale)")

par(mfrow = c(1, 1))


