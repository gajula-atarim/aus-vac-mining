<?php
/*
 * One-off deploy: Home presentation section: remove the download button.
 * Literal edits on widget avslidesh; each must match exactly once. Backup first.
 */
$u = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/30cc0e71950b9ad9db0d94364488026494d4fb03/wp-pages/home-slides/spec4.json';
$r = wp_remote_get( $u, array( 'timeout' => 60 ) );
$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
if ( sha1( $b ) !== '1c1e7d24462d2f96e60223d12f79c790a9c4ddf6' ) {
	echo "ABORT: spec sha1 mismatch\n";
	return;
}
$spec = json_decode( $b, true );
$raw  = get_post_meta( 36, '_elementor_data', true );
$d    = json_decode( $raw, true );
$err  = '';
$hit  = 0;
$walk = function ( &$els ) use ( &$walk, $spec, &$err, &$hit ) {
	foreach ( $els as &$el ) {
		if ( $el['id'] === $spec['el'] ) {
			$hit++;
			foreach ( $spec['edits'] as $i => $e ) {
				$el['settings']['html'] = str_replace( $e['old'], $e['new'], $el['settings']['html'], $n );
				if ( $n !== $e['n'] ) {
					$err .= "edit $i matched $n of {$e['n']}\n";
				}
			}
		}
		if ( ! empty( $el['elements'] ) ) {
			$walk( $el['elements'] );
		}
	}
};
$walk( $d );
if ( $err || 1 !== $hit ) {
	echo "ABORT\n$err" . "widget found $hit times\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/elementor-36.json', $raw );
update_post_meta( 36, '_elementor_data', wp_slash( wp_json_encode( $d ) ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\nedits: " . count( $spec['edits'] ) . "\ndone\n";
