provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "flight_data_bucket" {
  bucket = "flight-data-bucket-${random_id.bucket_id.hex}"
  acl    = "private"

  tags = {
    Name        = "Flight Data Bucket"
    Environment = "Hackathon"
  }
}

resource "random_id" "bucket_id" {
  byte_length = 8
}
