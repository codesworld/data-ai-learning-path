# Chinook schema reference

This describes the common Chinook relational schema used by the SQL lessons. Confirm actual table names, key constraints, and server-specific differences with `SHOW TABLES` and `SHOW CREATE TABLE`; forks may vary. The learning exercises do not alter this database.

## Tables and keys

| Table | Grain | Primary key | Foreign keys |
|---|---|---|---|
| Artist | One artist | `ArtistId` | — |
| Album | One album | `AlbumId` | `ArtistId` → Artist |
| MediaType | One media type | `MediaTypeId` | — |
| Genre | One genre | `GenreId` | — |
| Track | One track | `TrackId` | `AlbumId` → Album; `MediaTypeId` → MediaType; `GenreId` → Genre |
| Playlist | One playlist | `PlaylistId` | — |
| PlaylistTrack | One playlist-track membership | (`PlaylistId`, `TrackId`) | `PlaylistId` → Playlist; `TrackId` → Track |
| Employee | One employee | `EmployeeId` | `ReportsTo` → Employee (`EmployeeId`) |
| Customer | One customer | `CustomerId` | `SupportRepId` → Employee (`EmployeeId`) |
| Invoice | One invoice header | `InvoiceId` | `CustomerId` → Customer |
| InvoiceLine | One invoice line | `InvoiceLineId` | `InvoiceId` → Invoice; `TrackId` → Track |

A typical `Invoice` row is invoice-header grain, while `InvoiceLine` is line grain. Joining them repeats header fields per line. `Invoice.Total` and `InvoiceLine.UnitPrice * Quantity` are distinct measures and should be reconciled rather than mixed without a grain decision.

## Entity relationships

```mermaid
erDiagram
    ARTIST ||--o{ ALBUM : creates
    ALBUM ||--o{ TRACK : contains
    MEDIATYPE ||--o{ TRACK : classifies
    GENRE ||--o{ TRACK : classifies
    PLAYLIST ||--o{ PLAYLISTTRACK : includes
    TRACK ||--o{ PLAYLISTTRACK : appears_in
    EMPLOYEE o|--o{ EMPLOYEE : manages
    EMPLOYEE o|--o{ CUSTOMER : supports
    CUSTOMER ||--o{ INVOICE : receives
    INVOICE ||--|{ INVOICELINE : contains
    TRACK ||--o{ INVOICELINE : sold_as
```

The diagram shows logical relationships; verify whether every foreign key is physically declared in your local installation. The self-referencing Employee relationship has nullable `ReportsTo` for top-level employees. Playlist membership is many-to-many and uses a composite key. InvoiceLine is the bridge from invoice sales to tracks.

## Read-only inspection

```sql
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;
SHOW TABLES;
SHOW CREATE TABLE Employee;
SHOW CREATE TABLE Invoice;
SHOW CREATE TABLE InvoiceLine;
```
