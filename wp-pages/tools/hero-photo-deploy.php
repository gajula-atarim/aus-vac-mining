<?php
/*
 * One-off deploy: swap the Home hero photo for the enhanced version
 * (same photo; levels, colour, 2x Lanczos, sharpening; no AI). The image is
 * pinned to a commit and sha1-checked; the old URL must appear exactly once in
 * the hero widget before anything is written. Backup first.
 */
$img = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/a5b52b32f991db373dc9442685f079076abe1d7f/wp-pages/assets/client-photos/kris-biegaj-kalgoorlie-expo-2003-enhanced.jpg';
$r   = wp_remote_get( $img, array( 'timeout' => 60 ) );
$b   = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
if ( sha1( $b ) !== '12338878c24a8af207bba30a170f659cda1684cc' ) {
	echo "ABORT: image sha1 mismatch\n";
	return;
}
$up  = wp_upload_dir();
$old = trailingslashit( $up['baseurl'] ) . 'ausvac-client/kris-biegaj-kalgoorlie-expo-2003-large.jpg';
$new = trailingslashit( $up['baseurl'] ) . 'ausvac-client/kris-biegaj-kalgoorlie-expo-2003-enhanced.jpg';
$raw = get_post_meta( 36, '_elementor_data', true );
$d   = json_decode( $raw, true );
$n   = -1;
$walk = function ( &$els ) use ( &$walk, $old, $new, &$n ) {
	foreach ( $els as &$el ) {
		if ( 'avslidesh' === $el['id'] ) {
			$el['settings']['html'] = str_replace( $old, $new, $el['settings']['html'], $n );
		}
		if ( ! empty( $el['elements'] ) ) {
			$walk( $el['elements'] );
		}
	}
};
$walk( $d );
if ( 1 !== $n ) {
	echo "ABORT: hero photo URL matched $n of 1\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/elementor-36.json', $raw );
file_put_contents( trailingslashit( $up['basedir'] ) . 'ausvac-client/kris-biegaj-kalgoorlie-expo-2003-enhanced.jpg', $b );
update_post_meta( 36, '_elementor_data', wp_slash( wp_json_encode( $d ) ) );
$exc = get_option( 'litespeed.conf.media-lazy_exc' );
$exc = is_array( $exc ) ? $exc : (array) json_decode( (string) $exc, true );
if ( ! in_array( 'kris-biegaj-kalgoorlie-expo-2003-enhanced', $exc, true ) ) {
	$exc[] = 'kris-biegaj-kalgoorlie-expo-2003-enhanced';
	if ( class_exists( '\LiteSpeed\Conf' ) ) {
		\LiteSpeed\Conf::cls()->update_confs( array( 'media-lazy_exc' => $exc ) );
	}
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\nphoto: $new (" . strlen( $b ) . " bytes)\ndone\n";
