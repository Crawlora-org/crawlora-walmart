use crawlora_walmart::{Client, ModelWalmartSearchResponseDoc, WalmartSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .walmart
        .search(WalmartSearchParams {
            q: Some("coffee filters".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelWalmartSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
