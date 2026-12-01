<?php
/*
 * One-off deploy: Kris's presentation becomes the start of the Home page.
 *  - Removes the old hero (excavator video, #av-hero) and the excavator/truck
 *    loader animation in Areas We Serve (avload).
 *  - Inserts a new top section (#av-slides) with the slideshow widget.
 *  - Uploads the slide images to wp-content/uploads/ausvac-slides/.
 * spec.json and every image are pinned to a commit and sha1-checked; the page
 * layout is checked before anything is written. Backups first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/bbfe1996decf5b8be1982a85a2fd8ccdf6853ea5/wp-pages/';
$r    = wp_remote_get( $base . 'home-slides/spec.json', array( 'timeout' => 60 ) );
$b    = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
if ( sha1( $b ) !== 'd07f1213ca7b02712e438bc59ee8a0d748a88a1f' ) {
	echo "ABORT: spec sha1 mismatch\n";
	return;
}
$spec = json_decode( $b, true );
$imgs = array();
foreach ( $spec['files'] as $f ) {
	$r = wp_remote_get( $base . 'assets/slides/' . $f[0], array( 'timeout' => 60 ) );
	$d = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $d ) !== $f[1] ) {
		echo "ABORT: sha1 mismatch for {$f[0]}\n";
		return;
	}
	$imgs[ $f[0] ] = $d;
}

$raw = get_post_meta( 36, '_elementor_data', true );
$d   = json_decode( $raw, true );
$top = array_map( function ( $el ) { return $el['id']; }, $d );
if ( in_array( $spec['insert_id'], $top, true ) ) {
	echo "ABORT: slideshow already on Home\n";
	return;
}
if ( 'avhero' !== $top[0] ) {
	echo 'ABORT: Home does not start with the old hero (found ' . $top[0] . ")\n";
	return;
}
array_shift( $d );
$removed = 0;
$strip   = function ( &$els ) use ( &$strip, &$removed ) {
	foreach ( $els as $i => &$el ) {
		if ( 'avload' === $el['id'] ) {
			unset( $els[ $i ] );
			$removed++;
			continue;
		}
		if ( ! empty( $el['elements'] ) ) {
			$strip( $el['elements'] );
		}
	}
	$els = array_values( $els );
};
$strip( $d );
if ( 1 !== $removed ) {
	echo "ABORT: excavator loader widget found $removed times (expected 1)\n";
	return;
}
array_unshift( $d, array(
	'id'       => $spec['insert_id'],
	'elType'   => 'container',
	'settings' => array(
		'content_width' => 'full',
		'_element_id'   => 'av-slides',
		'padding'       => array( 'unit' => 'px', 'top' => '0', 'right' => '0', 'bottom' => '0', 'left' => '0', 'isLinked' => true ),
	),
	'elements' => array(
		array(
			'id'         => $spec['widget_id'],
			'elType'     => 'widget',
			'widgetType' => 'html',
			'settings'   => array( 'html' => $spec['widget_html'], '_title' => 'Presentation slideshow' ),
			'elements'   => array(),
		),
	),
	'isInner'  => false,
) );

$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/elementor-36.json', $raw );
$up  = wp_upload_dir();
$dir = trailingslashit( $up['basedir'] ) . 'ausvac-slides';
wp_mkdir_p( $dir );
foreach ( $imgs as $name => $data ) {
	file_put_contents( $dir . '/' . $name, $data );
}
update_post_meta( 36, '_elementor_data', wp_slash( wp_json_encode( $d ) ) );
$exc = get_option( 'litespeed.conf.media-lazy_exc' );
$exc = is_array( $exc ) ? $exc : (array) json_decode( (string) $exc, true );
foreach ( array( 'ausvac-slides', 'kris-biegaj-kalgoorlie-expo-2003-large' ) as $x ) {
	if ( ! in_array( $x, $exc, true ) ) {
		$exc[] = $x;
	}
}
if ( class_exists( '\LiteSpeed\Conf' ) ) {
	\LiteSpeed\Conf::cls()->update_confs( array( 'media-lazy_exc' => $exc ) );
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\nremoved: avhero, avload\ninserted: {$spec['insert_id']}\nimages: " . count( $imgs ) . "\ndone\n";
