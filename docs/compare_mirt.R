# Run after python experiments.py --full, with the R package mirt installed.
if (.Platform$OS.type == "windows") Sys.setlocale("LC_CTYPE", ".UTF-8")
if (dir.exists("r-library")) .libPaths(c(normalizePath("r-library"), .libPaths()))
library(mirt)
x <- as.matrix(read.csv("docs/experiment-data/irt-response.csv", header=FALSE))
reference <- mirt(x, 1, itemtype="2PL", verbose=FALSE)
pars <- coef(reference, IRTpars=TRUE, simplify=TRUE)$items
em <- read.csv("docs/experiment-data/irt-estimates.csv")
comparison <- data.frame(item=em$item, a_em=em$a_em, b_em=em$b_em,
                         a_mirt=pars[, "a"], b_mirt=pars[, "b"])
write.csv(comparison, "docs/experiment-data/mirt-comparison.csv", row.names=FALSE)
print(c(rmse_a=sqrt(mean((comparison$a_em-comparison$a_mirt)^2)),
        rmse_b=sqrt(mean((comparison$b_em-comparison$b_mirt)^2))))
