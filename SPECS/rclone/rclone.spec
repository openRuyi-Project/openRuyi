# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rclone
%define go_import_path  github.com/rclone/rclone

Name:           rclone
Version:        1.76.1
Release:        %autorelease
Summary:        Command-line file synchronization for cloud storage
License:        MIT
URL:            https://github.com/rclone/rclone
#!RemoteAsset:  sha256:5fc4291ed3323bf39ea073b030b02afecf0b016d9e465b66d59f03781877cdaf
Source0:        https://github.com/rclone/rclone/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# Remove the mobile tool dependency sentinel from the RPC shim.
Patch2000:      2000-remove-mobile-tool-dependency-sentinel.patch
# Keep go.mod runtime behavior when building outside module mode.
Patch2001:      2001-preserve-module-runtime-defaults-in-gopath-builds.patch
# Use a local release index for version discovery tests.
Patch2002:      2002-test-version-discovery-with-an-offline-http-fixture.patch
# Verify the S3 protocol code independently of client error formatting.
Patch2003:      2003-check-structured-s3-error-codes.patch
# Import the tagged Put.io client at its module root.
Patch2004:      2004-use-go-putio-v1-module-path.patch

BuildOption(build):  -ldflags="-X github.com/rclone/rclone/fs.Version=v%{version}"
# This integration test downloads and executes an external beta release.
BuildOption(check):  -timeout=20m -skip '^TestInstallOnLinux$' -ldflags="-X github.com/rclone/rclone/fs.Version=v%{version} -X runtime.godebugDefault=$rclone_godebug"

BuildRequires:  go >= 1.26
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/apache/arrow/go/v15)
BuildRequires:  fuse3
BuildRequires:  git
BuildRequires:  nfs-client
BuildRequires:  rsync
BuildRequires:  util-linux
BuildRequires:  go(bazil.org/fuse)
BuildRequires:  go(cloud.google.com/go/auth)
BuildRequires:  go(cloud.google.com/go/auth/oauth2adapt)
BuildRequires:  go(cloud.google.com/go/compute/metadata)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/azcore)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/azidentity)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/internal)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/azfile)
BuildRequires:  go(github.com/Azure/azure-sdk-for-go/sdk/storage/internal)
BuildRequires:  go(github.com/Azure/go-ntlmssp)
BuildRequires:  go(github.com/AzureAD/microsoft-authentication-library-for-go)
BuildRequires:  go(github.com/FilenCloudDienste/filen-sdk-go)
BuildRequires:  go(github.com/Files-com/files-sdk-go/v3)
BuildRequires:  go(github.com/IBM/go-sdk-core/v5)
BuildRequires:  go(github.com/Max-Sum/base32768)
BuildRequires:  go(github.com/Microsoft/go-winio)
BuildRequires:  go(github.com/ProtonMail/bcrypt)
BuildRequires:  go(github.com/ProtonMail/gluon)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-srp)
BuildRequires:  go(github.com/ProtonMail/gopenpgp/v3)
BuildRequires:  go(github.com/PuerkitoBio/goquery)
BuildRequires:  go(github.com/STARRY-S/zip)
BuildRequires:  go(github.com/a1ex3/zstd-seekable-format-go/pkg)
BuildRequires:  go(github.com/a8m/tree)
BuildRequires:  go(github.com/aalpar/deheap)
BuildRequires:  go(github.com/adrg/xdg)
BuildRequires:  go(github.com/anacrolix/dms)
BuildRequires:  go(github.com/anchore/go-lzo)
BuildRequires:  go(github.com/andybalholm/brotli)
BuildRequires:  go(github.com/andybalholm/cascadia)
BuildRequires:  go(github.com/apache/arrow-go/v18)
BuildRequires:  go(github.com/appscode/go-querystring)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/aws/protocol/eventstream)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/config)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/credentials)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/feature/ec2/imds)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/feature/s3/manager)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/internal/configsources)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/internal/endpoints/v2)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/internal/v4a)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/checksum)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/presigned-url)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/internal/s3shared)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/s3)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/signin)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/sso)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/ssooidc)
BuildRequires:  go(github.com/aws/aws-sdk-go-v2/service/sts)
BuildRequires:  go(github.com/aws/smithy-go)
BuildRequires:  go(github.com/bahlo/generic-list-go)
BuildRequires:  go(github.com/beorn7/perks)
BuildRequires:  go(github.com/bodgit/plumbing)
BuildRequires:  go(github.com/bodgit/sevenzip)
BuildRequires:  go(github.com/bodgit/windows)
BuildRequires:  go(github.com/boombuler/barcode)
BuildRequires:  go(github.com/bradenaw/juniper)
BuildRequires:  go(github.com/buengese/sgzip)
BuildRequires:  go(github.com/buger/jsonparser)
BuildRequires:  go(github.com/calebcase/tmpfile)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/chilts/sid)
BuildRequires:  go(github.com/clipperhouse/displaywidth)
BuildRequires:  go(github.com/clipperhouse/uax29/v2)
BuildRequires:  go(github.com/cloudflare/circl)
BuildRequires:  go(github.com/cloudinary/cloudinary-go/v2)
BuildRequires:  go(github.com/cloudsoda/go-smb2)
BuildRequires:  go(github.com/cloudsoda/sddl)
BuildRequires:  go(github.com/colinmarc/hdfs/v2)
BuildRequires:  go(github.com/coreos/go-semver)
BuildRequires:  go(github.com/coreos/go-systemd/v22)
BuildRequires:  go(github.com/cpuguy83/go-md2man/v2)
BuildRequires:  go(github.com/creasty/defaults)
BuildRequires:  go(github.com/cronokirby/saferith)
BuildRequires:  go(github.com/diskfs/go-diskfs)
BuildRequires:  go(github.com/dop251/scsu)
BuildRequires:  go(github.com/dromara/dongle)
BuildRequires:  go(github.com/dropbox/dropbox-sdk-go-unofficial/v6)
BuildRequires:  go(github.com/dsnet/compress)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/ebitengine/purego)
BuildRequires:  go(github.com/emersion/go-message)
BuildRequires:  go(github.com/emersion/go-vcard)
BuildRequires:  go(github.com/felixge/httpsnoop)
BuildRequires:  go(github.com/flynn/noise)
BuildRequires:  go(github.com/gabriel-vasile/mimetype)
BuildRequires:  go(github.com/gdamore/encoding)
BuildRequires:  go(github.com/gdamore/tcell/v3)
BuildRequires:  go(github.com/geoffgarside/ber)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/go-git/go-billy/v5)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/go-logr/stdr)
BuildRequires:  go(github.com/go-ole/go-ole)
BuildRequires:  go(github.com/go-openapi/errors)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/go-playground/locales)
BuildRequires:  go(github.com/go-playground/universal-translator)
BuildRequires:  go(github.com/go-playground/validator/v10)
BuildRequires:  go(github.com/go-resty/resty/v2)
BuildRequires:  go(github.com/go-viper/mapstructure/v2)
BuildRequires:  go(github.com/goccy/go-json)
BuildRequires:  go(github.com/gofrs/flock)
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/golang-jwt/jwt/v5)
BuildRequires:  go(github.com/google/btree)
BuildRequires:  go(github.com/google/flatbuffers)
BuildRequires:  go(github.com/google/s2a-go)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/googleapis/enterprise-certificate-proxy)
BuildRequires:  go(github.com/googleapis/gax-go/v2)
BuildRequires:  go(github.com/gorilla/schema)
BuildRequires:  go(github.com/hanwen/go-fuse/v2)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-retryablehttp)
BuildRequires:  go(github.com/hashicorp/go-uuid)
BuildRequires:  go(github.com/hashicorp/golang-lru/v2)
BuildRequires:  go(github.com/inconshreveable/mousetrap)
BuildRequires:  go(github.com/internxt/rclone-adapter)
BuildRequires:  go(github.com/jcmturner/aescts/v2)
BuildRequires:  go(github.com/jcmturner/dnsutils/v2)
BuildRequires:  go(github.com/jcmturner/gofork)
BuildRequires:  go(github.com/jcmturner/goidentity/v6)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8)
BuildRequires:  go(github.com/jcmturner/rpc/v2)
BuildRequires:  go(github.com/jlaffaye/ftp)
BuildRequires:  go(github.com/jtolio/noiseconn)
BuildRequires:  go(github.com/jzelinskie/whirlpool)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/klauspost/crc32)
BuildRequires:  go(github.com/klauspost/pgzip)
BuildRequires:  go(github.com/koofr/go-httpclient)
BuildRequires:  go(github.com/koofr/go-koofrclient)
BuildRequires:  go(github.com/kr/fs)
BuildRequires:  go(github.com/kylelemons/godebug)
BuildRequires:  go(github.com/lanrat/extsort)
BuildRequires:  go(github.com/leodido/go-urn)
BuildRequires:  go(github.com/lpar/calendar)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/lufia/plan9stats)
BuildRequires:  go(github.com/mailru/easyjson)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/mholt/archives)
BuildRequires:  go(github.com/mikelolasagasti/xz)
BuildRequires:  go(github.com/minio/crc64nvme)
BuildRequires:  go(github.com/minio/md5-simd)
BuildRequires:  go(github.com/minio/minio-go/v7)
BuildRequires:  go(github.com/minio/minlz)
BuildRequires:  go(github.com/minio/xxml)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/moby/sys/mountinfo)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/ncw/swift/v2)
BuildRequires:  go(github.com/nwaples/rardecode/v2)
BuildRequires:  go(github.com/oklog/ulid/v2)
BuildRequires:  go(github.com/onsi/ginkgo)
BuildRequires:  go(github.com/oracle/oci-go-sdk/v65)
BuildRequires:  go(github.com/panjf2000/ants/v2)
BuildRequires:  go(github.com/patrickmn/go-cache)
BuildRequires:  go(github.com/pengsrc/go-shared)
BuildRequires:  go(github.com/peterh/liner)
BuildRequires:  go(github.com/philhofer/fwd)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/pkg/browser)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/pkg/sftp)
BuildRequires:  go(github.com/pkg/xattr)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/power-devops/perfstat)
BuildRequires:  go(github.com/pquerna/otp)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/prometheus/client_model)
BuildRequires:  go(github.com/prometheus/common)
BuildRequires:  go(github.com/prometheus/procfs)
BuildRequires:  go(github.com/putdotio/go-putio) >= 1.7.4
BuildRequires:  go(github.com/rasky/go-xdr)
BuildRequires:  go(github.com/rclone/Proton-API-Bridge)
BuildRequires:  go(github.com/rclone/go-proton-api)
BuildRequires:  go(github.com/rclone/gofakes3)
BuildRequires:  go(github.com/relvacode/iso8601)
BuildRequires:  go(github.com/rfjakob/eme)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/rogpeppe/go-internal)
BuildRequires:  go(github.com/rs/xid)
BuildRequires:  go(github.com/russross/blackfriday/v2)
BuildRequires:  go(github.com/ryszard/goskiplist)
BuildRequires:  go(github.com/sabhiram/go-gitignore)
BuildRequires:  go(github.com/samber/lo)
BuildRequires:  go(github.com/shirou/gopsutil/v4)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/skratchdot/open-golang)
BuildRequires:  go(github.com/smartystreets/goconvey)
BuildRequires:  go(github.com/sony/gobreaker/v2)
BuildRequires:  go(github.com/sorairolake/lzip-go)
BuildRequires:  go(github.com/spacemonkeygo/monkit/v3)
BuildRequires:  go(github.com/spf13/afero)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stangelandcl/ppmd)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/t3rm1n4l/go-mega)
BuildRequires:  go(github.com/tinylib/msgp)
BuildRequires:  go(github.com/tklauser/go-sysconf)
BuildRequires:  go(github.com/tklauser/numcpus)
BuildRequires:  go(github.com/ulikunitz/xz)
BuildRequires:  go(github.com/unknwon/goconfig)
BuildRequires:  go(github.com/willscott/go-nfs)
BuildRequires:  go(github.com/willscott/go-nfs-client)
BuildRequires:  go(github.com/wk8/go-ordered-map/v2)
BuildRequires:  go(github.com/xanzy/ssh-agent)
BuildRequires:  go(github.com/youmark/pkcs8)
BuildRequires:  go(github.com/yunify/qingstor-sdk-go/v3)
BuildRequires:  go(github.com/yusufpapurcu/wmi)
BuildRequires:  go(github.com/zeebo/blake3)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(go.etcd.io/bbolt)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/log)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(go4.org)
BuildRequires:  go(goftp.io/server/v2)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/image)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(google.golang.org/api)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/ini.v1)
BuildRequires:  go(gopkg.in/natefinch/lumberjack.v2)
BuildRequires:  go(gopkg.in/validator.v2)
BuildRequires:  go(gopkg.in/yaml.v2)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(moul.io/http2curl/v2)
BuildRequires:  go(sigs.k8s.io/yaml)
BuildRequires:  go(storj.io/common)
BuildRequires:  go(storj.io/drpc)
BuildRequires:  go(storj.io/eventkit)
BuildRequires:  go(storj.io/infectious)
BuildRequires:  go(storj.io/picobuf)
BuildRequires:  go(storj.io/uplink)

Requires:       fuse3
Requires:       lsof
Requires:       nfs-client
Requires:       openssh-clients
Requires:       rpm
Requires:       sudo
Requires:       util-linux
Requires:       xdg-utils

%description
Rclone synchronizes files and directories between local storage and cloud
storage services. It supports copying, checksumming, encryption, mounting,
and serving remote storage through a common command-line interface.

%package     -n go-github-rclone-rclone
Summary:        Go source for rclone
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(bazil.org/fuse)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/azcore)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/azidentity)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azblob)
Requires:       go(github.com/Azure/azure-sdk-for-go/sdk/storage/azfile)
Requires:       go(github.com/Azure/go-ntlmssp)
Requires:       go(github.com/FilenCloudDienste/filen-sdk-go)
Requires:       go(github.com/Files-com/files-sdk-go/v3)
Requires:       go(github.com/IBM/go-sdk-core/v5)
Requires:       go(github.com/Max-Sum/base32768)
Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/a1ex3/zstd-seekable-format-go/pkg)
Requires:       go(github.com/a8m/tree)
Requires:       go(github.com/aalpar/deheap)
Requires:       go(github.com/adrg/xdg)
Requires:       go(github.com/anacrolix/dms)
Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/aws/aws-sdk-go-v2)
Requires:       go(github.com/aws/aws-sdk-go-v2/config)
Requires:       go(github.com/aws/aws-sdk-go-v2/credentials)
Requires:       go(github.com/aws/aws-sdk-go-v2/feature/s3/manager)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/s3)
Requires:       go(github.com/aws/aws-sdk-go-v2/service/sts)
Requires:       go(github.com/aws/smithy-go)
Requires:       go(github.com/buengese/sgzip)
Requires:       go(github.com/cloudinary/cloudinary-go/v2)
Requires:       go(github.com/cloudsoda/go-smb2)
Requires:       go(github.com/colinmarc/hdfs/v2)
Requires:       go(github.com/coreos/go-semver)
Requires:       go(github.com/coreos/go-systemd/v22)
Requires:       go(github.com/diskfs/go-diskfs)
Requires:       go(github.com/dop251/scsu)
Requires:       go(github.com/dropbox/dropbox-sdk-go-unofficial/v6)
Requires:       go(github.com/gabriel-vasile/mimetype)
Requires:       go(github.com/gdamore/tcell/v3)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/go-git/go-billy/v5)
Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/hanwen/go-fuse/v2)
Requires:       go(github.com/hashicorp/golang-lru/v2)
Requires:       go(github.com/internxt/rclone-adapter)
Requires:       go(github.com/jcmturner/gokrb5/v8)
Requires:       go(github.com/jlaffaye/ftp)
Requires:       go(github.com/jzelinskie/whirlpool)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/koofr/go-httpclient)
Requires:       go(github.com/koofr/go-koofrclient)
Requires:       go(github.com/lanrat/extsort)
Requires:       go(github.com/mattn/go-colorable)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/mholt/archives)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/moby/sys/mountinfo)
Requires:       go(github.com/ncw/swift/v2)
Requires:       go(github.com/oracle/oci-go-sdk/v65)
Requires:       go(github.com/patrickmn/go-cache)
Requires:       go(github.com/peterh/liner)
Requires:       go(github.com/pkg/sftp)
Requires:       go(github.com/pkg/xattr)
Requires:       go(github.com/pquerna/otp)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(github.com/putdotio/go-putio) >= 1.7.4
Requires:       go(github.com/rclone/Proton-API-Bridge)
Requires:       go(github.com/rclone/go-proton-api)
Requires:       go(github.com/rclone/gofakes3)
Requires:       go(github.com/rfjakob/eme)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/shirou/gopsutil/v4)
Requires:       go(github.com/skratchdot/open-golang)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/t3rm1n4l/go-mega)
Requires:       go(github.com/unknwon/goconfig)
Requires:       go(github.com/willscott/go-nfs)
Requires:       go(github.com/wk8/go-ordered-map/v2)
Requires:       go(github.com/xanzy/ssh-agent)
Requires:       go(github.com/youmark/pkcs8)
Requires:       go(github.com/yunify/qingstor-sdk-go/v3)
Requires:       go(github.com/zeebo/blake3)
Requires:       go(github.com/zeebo/xxh3)
Requires:       go(go.etcd.io/bbolt)
Requires:       go(goftp.io/server/v2)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/api)
Requires:       go(gopkg.in/natefinch/lumberjack.v2)
Requires:       go(gopkg.in/validator.v2)
Requires:       go(gopkg.in/yaml.v3)
Requires:       go(moul.io/http2curl/v2)
Requires:       go(storj.io/uplink)

%description -n go-github-rclone-rclone
Reusable Go source for rclone, including its storage backends, filesystem
operations, virtual filesystem, and command implementations.

%install -a
install -D -m 0644 rclone.1 %{buildroot}%{_mandir}/man1/rclone.1
install -d %{buildroot}%{_datadir}/bash-completion/completions
install -d %{buildroot}%{_datadir}/zsh/site-functions
install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
./rclone completion bash - > %{buildroot}%{_datadir}/bash-completion/completions/rclone
./rclone completion zsh - > %{buildroot}%{_datadir}/zsh/site-functions/_rclone
./rclone completion fish - > %{buildroot}%{_datadir}/fish/vendor_completions.d/rclone.fish
rm -f %{_name}
%buildsystem_golangmodules_install

%check -p
export RCLONE_CONFIG=/notfound
export PATH=%{buildroot}%{_bindir}:$PATH
# Give test binaries the same defaults as the packaged main program.
rclone_godebug=$(GO111MODULE=off %__go list -find -f '{{.DefaultGODEBUG}}' .)
test -n "$rclone_godebug"
%{buildroot}%{_bindir}/rclone version

%files
%doc README.md MANUAL.md
%license COPYING
%{_bindir}/rclone
%{_mandir}/man1/rclone.1*
%{_datadir}/bash-completion/completions/rclone
%{_datadir}/zsh/site-functions/_rclone
%{_datadir}/fish/vendor_completions.d/rclone.fish

%files -n go-github-rclone-rclone
%license COPYING
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
