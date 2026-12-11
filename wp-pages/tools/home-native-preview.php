<?php
/*
 * Preview stage for the native Home page: creates (or updates) a separate,
 * unlinked page "home-native-preview" with the native Elementor build, appends
 * the Home native CSS block to the end of the site-fixes file (replacing an
 * earlier Home block if there is one) and updates ausvac-story-modal.js (the
 * "Read the full story" popup also works with the native button + text). The
 * live Home page is NOT touched. It reports whether the live Home is still
 * identical to the copy the build was made from. Files sha1-checked; backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/97da4c9961e7da97265483e0c3d7a7427c998dc6/wp-pages/';
$want = array(
	'home-native/data.json'              => '856620fde0aef4cb41fc76970fe7fb958950434a',
	'home-native/home-native.css'        => '8fa12c5834ec26af7542bf5788f32429fc26b33e',
	'home-native/live-tree.json'         => '2abd9bb221c3962242541740b6fdf9b7c86b4bc2',
	'theme/assets/ausvac-story-modal.js' => '6a1866dab1d6ee6c0440cec41b7a503317788250',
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
$src_id = (int) get_option( 'page_on_front' );
if ( 36 !== $src_id ) {
	echo "ABORT: front page is $src_id, expected 36\n";
	return;
}
$dir = get_stylesheet_directory() . '/assets/';
$jsf = $dir . 'ausvac-story-modal.js';
$js  = file_get_contents( $jsf );
if ( ! in_array( sha1( $js ), array( 'a5ce5bd77ed24601f3e3ce4c1c93231489de4c03', '6a1866dab1d6ee6c0440cec41b7a503317788250' ), true ) ) {
	echo 'ABORT: live ausvac-story-modal.js is not the expected version (' . sha1( $js ) . ")\n";
	return;
}
$cssf = $dir . 'ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
if ( false === strpos( $css, 'Publications page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Publications native block\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
file_put_contents( $bk . '/ausvac-story-modal.js', $js );
$mark = '/* ===== Home page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false !== $p ) {
	$css = substr( $css, 0, $p );
}
file_put_contents( $cssf, rtrim( $css ) . "\n" . $got['home-native/home-native.css'] );
file_put_contents( $jsf, $got['theme/assets/ausvac-story-modal.js'] );
echo 'site-fixes now sha1 ' . sha1_file( $cssf ) . "\n";

/* live Home vs. the copy the native build was made from */
$live = json_decode( get_post_meta( $src_id, '_elementor_data', true ), true );
$tree = json_decode( $got['home-native/live-tree.json'], true );
echo 'live Home data: ' . ( $live == $tree ? 'same as repo copy' : 'DIFFERENT from repo copy' ) . "\n";
if ( $live != $tree ) {
	foreach ( (array) $live as $i => $sec ) {
		$t = isset( $tree[ $i ] ) ? $tree[ $i ] : null;
		echo '  section ' . $sec['id'] . ': ' . ( $sec == $t ? 'same' : 'different' ) . "\n";
	}
}

$page = get_page_by_path( 'home-native-preview' );
$id   = $page ? $page->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Home (native preview)', 'post_name' => 'home-native-preview' ) );
if ( ! $id || is_wp_error( $id ) ) {
	echo "ABORT: could not create preview page\n";
	return;
}
update_post_meta( $id, '_elementor_edit_mode', 'builder' );
update_post_meta( $id, '_elementor_template_type', 'wp-page' );
update_post_meta( $id, '_wp_page_template', get_post_meta( $src_id, '_wp_page_template', true ) );
update_post_meta( $id, '_elementor_version', get_post_meta( $src_id, '_elementor_version', true ) );
$ps = get_post_meta( $src_id, '_elementor_page_settings', true );
if ( $ps ) {
	update_post_meta( $id, '_elementor_page_settings', $ps );
}
update_post_meta( $id, '_elementor_data', wp_slash( $got['home-native/data.json'] ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\npreview: " . get_permalink( $id ) . " (id $id)\ndone\n";
