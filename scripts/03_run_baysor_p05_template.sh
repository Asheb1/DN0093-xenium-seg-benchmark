# Template for running Baysor with 10x-recommended starting prior (0.5) and fixed scale (-s)
# Update paths and -s (expected cell radius in microns for your tissue) before running.
# Reference: https://www.10xgenomics.com/analysis-guides/using-baysor-to-perform-xenium-cell-segmentation

baysor run \
  -x x_location -y y_location -g feature_name \
  -s 10 \
  --prior-segmentation-confidence 0.5 \
  -o ./baysor_p05_out/ \
  /path/to/DN0093/transcripts.csv \
  /path/to/DN0093/xenium_default_prior_mask.tif
