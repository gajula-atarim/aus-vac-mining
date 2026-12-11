<?php
/*
 * Preview stage for the native Publications page: creates (or updates) a
 * separate, unlinked page "publications-native-preview" with the native
 * Elementor build, writes the native CSS blocks (Company, Services – hero
 * intro width fix – and the new Publications block) to the end of the
 * site-fixes file, and updates ausvac-pages.js (the topic filter also works
 * with the native chip links). The live pages are NOT touched. It also reports
 * whether each live Publications section is still identical to the repo copy
 * the build was made from. Files sha1-checked; backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/5382d0930669a42acb746a2393213c4114cc1ae3/wp-pages/';
$want = array(
	'publications-native/data.json'               => '87bcc7e07a4ea7b4ed6fd02521f1732e970c9ca6',
	'publications-native/publications-native.css' => '0716e8b86060daafbef07ae929c8443800b41b48',
	'services-native/services-native.css'         => '3976804ab1b420552855047e2d845b6f86dd04e1',
	'company-native/company-native.css'           => 'b15e6d04709e1999656c1b2b364767226ead3866',
	'theme/assets/ausvac-pages.js'                => '958e5a93a9a4177136cb12c2d86b19752ea0174a',
);
$got = array();
foreach ( $want as $f => $sh ) {
	$r = wp_remote_get( $base . $f, array( 'timeout' => 60 ) );
	$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $b ) !== $sh ) {
		echo "ABORT: sha1 mismatch for $f\n";
		return;
	}
	$got[ $f ] = $b;
}
$src = get_page_by_path( 'publications' );
if ( ! $src ) {
	echo "ABORT: live Publications page not found\n";
	return;
}
$dir  = get_stylesheet_directory() . '/assets/';
$jsf  = $dir . 'ausvac-pages.js';
$js   = file_get_contents( $jsf );
if ( '876d9800ee79156337a75973f96082f2f9b99d89' !== sha1( $js ) ) {
	echo 'ABORT: live ausvac-pages.js is not the expected version (' . sha1( $js ) . ")\n";
	return;
}
$cssf = $dir . 'ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
$mark = '/* ===== Company page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false === $p || false === strpos( $css, 'Services page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Company/Services native block\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
file_put_contents( $bk . '/ausvac-pages.js', $js );
$css = rtrim( substr( $css, 0, $p ) );
file_put_contents( $cssf, $css . "\n" . rtrim( $got['company-native/company-native.css'], "\n" ) . "\n" . rtrim( $got['services-native/services-native.css'], "\n" ) . "\n" . $got['publications-native/publications-native.css'] );
file_put_contents( $jsf, $got['theme/assets/ausvac-pages.js'] );

/* live Publications sections vs. the repo copy the native build was made from */
$expect = array(
	'23817f7' => '41fe8e41c557dbdca1187e79e5474557d1448e96', 'f047a5a' => '89958511bc824a7e2bb6995bc4fa306c46c9f997',
	'bddfbeb' => '21e3dcf6e916c5491a93c0a58d7a1a0b8011052c', '1c95b49' => 'c8989c1e2695daa68c575f1f73e64fc8c405e6ad',
);
$live = json_decode( get_post_meta( $src->ID, '_elementor_data', true ), true );
foreach ( (array) $live[0]['elements'] as $el ) {
	$id = $el['id'];
	$ok = isset( $expect[ $id ] ) && sha1( (string) $el['settings']['html'] ) === $expect[ $id ];
	echo "live section $id: " . ( $ok ? 'same as repo' : 'DIFFERENT' ) . "\n";
}

$page = get_page_by_path( 'publications-native-preview' );
$id   = $page ? $page->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Publications (native preview)', 'post_name' => 'publications-native-preview' ) );
if ( ! $id || is_wp_error( $id ) ) {
	echo "ABORT: could not create preview page\n";
	return;
}
update_post_meta( $id, '_elementor_edit_mode', 'builder' );
update_post_meta( $id, '_elementor_template_type', 'wp-page' );
update_post_meta( $id, '_wp_page_template', get_post_meta( $src->ID, '_wp_page_template', true ) );
update_post_meta( $id, '_elementor_version', get_post_meta( $src->ID, '_elementor_version', true ) );
$ps = get_post_meta( $src->ID, '_elementor_page_settings', true );
if ( $ps ) {
	update_post_meta( $id, '_elementor_page_settings', $ps );
}
update_post_meta( $id, '_elementor_data', wp_slash( $got['publications-native/data.json'] ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "live Publications page id: {$src->ID}\nbackup: $bk\npreview: " . get_permalink( $id ) . " (id $id)\ndone\n";
