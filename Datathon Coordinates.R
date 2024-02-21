# Install and load necessary packages
if (!require("httr")) install.packages("httr")
library(httr)
if (!require("jsonlite")) install.packages("jsonlite")
library(jsonlite)
library(readr)
library(dplyr)

dataset <- read_csv("final_dataset.csv")

# Define the function to query the Nominatim API
get_coordinates <- function(address) {
  base_url <- "https://nominatim.openstreetmap.org/search?"
  query <- paste("q=", URLencode(address), "&format=json&limit=1", sep="")
  response <- GET(paste0(base_url, query))
  
  # Check if the response is successful
  if (http_type(response) == "application/json") {
    data <- content(response, as = "text", encoding = "UTF-8")
    data <- fromJSON(data)
    
    # Check if data is not empty and contains latitude and longitude
    if (length(data) > 0 && !is.null(data$lat) && !is.null(data$lon)) {
      return(c(lat = as.numeric(data$lat[1]), lon = as.numeric(data$lon[1])))
    } else {
      return(c(lat = NA, lon = NA))
    }
  } else {
    return(c(lat = NA, lon = NA))
  }
}

# Apply the function to each address in the dataset
coordinates <- t(sapply(dataset$modified_full_address, get_coordinates))

# Add the coordinates to the dataset
dataset$latitude <- coordinates[, "lat"]
dataset$longitude <- coordinates[, "lon"]

# Handle potential API rate limiting
Sys.sleep(1)

# 进一步清洗逻辑
# 1. 找出目前还缺乏坐标数据的行，分析数据缺乏的原因
#    目前的发现：1.缺乏街道号，但是可以尝试凭借街道名可否确定地址，不过这样的话
#    代码需要调整，NaN要填充placeholder进去(OK)
#    2.可能RUE要重新填充回去(OK9)
#    3.剩下的看多少是拼写错误，手动更改一下

# 找出还缺乏坐标数据的行
missing_coordinates <- dataset[is.na(dataset$latitude) | is.na(dataset$longitude), ]
nrow(missing_coordinates)
missing_coordinates

# 使用distinct计算具有独特modified_full_address值的行数
distinct_addresses_count <- missing_coordinates %>%
  distinct(modified_full_address) %>%
  nrow()

# 打印结果
print(distinct_addresses_count)

# Save the enriched dataset with coordinates
write.csv(missing_coordinates, "missing_coordinates.csv", row.names = FALSE)
write.csv(dataset, "aed_loc_filtered.csv", row.names = FALSE)
