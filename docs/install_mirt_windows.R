# Optional local Windows installation of CRAN binary packages for comparison.
Sys.setlocale("LC_CTYPE", ".UTF-8")
lib <- normalizePath("r-library", mustWork=FALSE)
dir.create(lib, showWarnings=FALSE, recursive=TRUE)
repo <- "https://cloud.r-project.org"
available <- available.packages(repos=repo, type="win.binary")
deps <- unique(c("mirt", unlist(tools::package_dependencies(
  "mirt", db=available, which=c("Depends", "Imports", "LinkingTo"), recursive=TRUE))))
needed <- setdiff(deps, c("R", rownames(installed.packages(lib.loc=c(lib, .libPaths())))))
if (length(needed)) {
  cache <- tempfile("cran-binaries-")
  dir.create(cache)
  files <- download.packages(needed, destdir=cache, available=available, repos=repo, type="win.binary")
  if (nrow(files) != length(needed)) stop("Some binary packages could not be downloaded.")
  for (file in files[, 2]) unzip(file, exdir=lib)
  unlink(cache, recursive=TRUE)
}
.libPaths(c(lib, .libPaths()))
stopifnot(requireNamespace("mirt", quietly=TRUE))
cat("mirt", as.character(packageVersion("mirt")), "ready in", lib, "\n")
