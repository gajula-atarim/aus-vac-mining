<?php
/*
 * One-off deploy: Home start v2. Replaces the html of the slideshow widget
 * (avslidesh) with the split hero (Kris at the Kalgoorlie Mining Expo 2003)
 * followed by the slideshow of his slides 3-16. The live widget must still be
 * exactly the v1 html (sha1-checked) before it is replaced. Backup first.
 */
$u = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/ac61bfe029bdfff551cc30e056baf25d8237f793/wp-pages/home-slides/spec2.json';
$r = wp_remote_get( $u, array( 'timeout' => 60 ) );
$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
if ( sha1( $b ) !== 'd60b1c9db28f01683858f09e36aae3e5bfb917e1' ) {
	echo "ABORT: spec sha1 mismatch\n";
	return;
}
$spec = json_decode( $b, true );
$raw  = get_post_meta( 36, '_elementor_data', true );
$d    = json_decode( $raw, true );
$hit  = 0;
$err  = '';
$walk = function ( &$els ) use ( &$walk, $spec, &$hit, &$err ) {
	foreach ( $els as &$el ) {
		if ( $el['id'] === $spec['widget_id'] ) {
			if ( sha1( $el['settings']['html'] ) !== $spec['old_sha1'] ) {
				$err = 'widget html is not the expected v1 version';
				return;
			}
			$el['settings']['html'] = $spec['html'];
			$hit++;
		}
		if ( ! empty( $el['elements'] ) ) {
			$walk( $el['elements'] );
		}
	}
};
$walk( $d );
if ( $err || 1 !== $hit ) {
	echo 'ABORT: ' . ( $err ? $err : "widget found $hit times" ) . "\n";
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
echo "backup: $bk\nreplaced: {$spec['widget_id']}\ndone\n";
