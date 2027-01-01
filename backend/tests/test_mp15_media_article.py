import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_ARTICLE = {
    "article_id": "article-demo",
    "title": "Synthetic editorial record",
    "author_reference": "author-demo",
    "rights_statement": "Rights declaration supplied by the author",
    "language": "fr",
    "publication_status": "draft",
    "published_at": None,
}


def test_media_article_preview_accepts_draft_without_publication_date():
    component, normalized = preview_domain_payload("MP15", VALID_ARTICLE)

    assert component == "MediaArticle"
    assert normalized["publication_status"] == "draft"
    assert normalized["published_at"] is None


def test_media_article_preview_requires_timezone_for_publication_date():
    with pytest.raises(ValidationError, match="timezone"):
        preview_domain_payload(
            "MP15",
            {**VALID_ARTICLE, "published_at": "2027-01-02T10:00:00"},
        )

    _, normalized = preview_domain_payload(
        "MP15",
        {**VALID_ARTICLE, "published_at": "2027-01-02T10:00:00+00:00"},
    )
    assert normalized["published_at"] == "2027-01-02T10:00:00Z"


def test_media_article_preview_rejects_invalid_language_status_and_unknown_publish_flag():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP15", {**VALID_ARTICLE, "language": "French"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP15", {**VALID_ARTICLE, "publication_status": "live"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP15", {**VALID_ARTICLE, "publish_now": True})
