require_relative "lib/crawlora/walmart/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-walmart"
  spec.version = Crawlora::Walmart::VERSION
  spec.summary = "Walmart API client for Crawlora (3 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Walmart API. Access product search, product details, and customer reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-walmart", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-walmart/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
