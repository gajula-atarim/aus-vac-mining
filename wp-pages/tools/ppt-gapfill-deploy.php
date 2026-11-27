<?php
/*
 * One-off deploy: PowerPoint gap fill (slides 1, 6, 7, 9, 10, 12, 13-16).
 * Services: revenue panel + project stages (Benefits), Machine paragraph and
 * co-author line, stat tiles. Home: stat tiles (projects map copy), Our Story.
 * spec.json is pinned to a commit and sha1-checked; every literal edit must
 * match its exact count before anything is written. Backups first.
 */
$u = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/b81db350bab37f5128010c1ae38d59dbb27461ca/wp-pages/ppt-update/spec.json';
$r = wp_remote_get( $u, array( 'timeout' => 60 ) );
$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
if ( sha1( $b ) !== 'ec85b2111792b40062841b6f6e6f433c94c44e93' ) {
	echo "ABORT: spec sha1 mismatch\n";
	return;
}
$spec = json_decode( $b, true );
$out  = array();
foreach ( $spec['posts'] as $pid => $edits ) {
	$raw  = get_post_meta( (int) $pid, '_elementor_data', true );
	$d    = json_decode( $raw, true );
	$seen = array();
	$err  = '';
	$walk = function ( &$els ) use ( &$walk, $edits, &$seen, &$err ) {
		foreach ( $els as &$el ) {
			foreach ( $edits as $i => $e ) {
				if ( $el['id'] === $e['el'] ) {
					$h = isset( $el['settings'][ $e['key'] ] ) ? $el['settings'][ $e['key'] ] : '';
					$h = str_replace( $e['old'], $e['new'], $h, $n );
					if ( $n !== $e['n'] ) {
						$err .= "{$e['el']}.{$e['key']} edit $i matched $n of {$e['n']}\n";
					}
					$el['settings'][ $e['key'] ] = $h;
					$seen[ $i ]                  = true;
				}
			}
			if ( ! empty( $el['elements'] ) ) {
				$walk( $el['elements'] );
			}
		}
	};
	$walk( $d );
	if ( $err || count( $seen ) !== count( $edits ) ) {
		echo "ABORT: post $pid\n$err" . 'edits reached: ' . count( $seen ) . ' of ' . count( $edits ) . "\n";
		return;
	}
	$out[ $pid ] = array( $raw, $d );
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
foreach ( $out as $pid => $v ) {
	file_put_contents( $bk . "/elementor-$pid.json", $v[0] );
}
foreach ( $out as $pid => $v ) {
	update_post_meta( (int) $pid, '_elementor_data', wp_slash( wp_json_encode( $v[1] ) ) );
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\n";
foreach ( $spec['posts'] as $pid => $e ) {
	echo "post $pid: " . count( $e ) . " edits\n";
}
echo "done\n";
