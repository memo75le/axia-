<?php
// AXIA SDK PHP — statut SCAFFOLD_ONLY, aucune opération réseau.
declare(strict_types=1);

final class AxiaClient
{
    /** Endpoint réel [À FOURNIR] */
    public function __construct(private string $baseUrl)
    {
        if ($baseUrl === '') {
            throw new \RuntimeException('AXIA SDK: endpoint [À FOURNIR]');
        }
    }
}
